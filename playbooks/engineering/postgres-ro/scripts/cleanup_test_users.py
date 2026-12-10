#!/usr/bin/env python3
"""Remove contas de teste recentes do Sharebook com prévia segura por padrão.

O script nunca imprime nomes ou e-mails. Sem --yes, ele apenas mostra as
contagens do escopo. A remoção roda numa única transação no Postgres da VPS.
"""
from __future__ import annotations

import argparse
import base64
import csv
import io
import shlex
import sys
from datetime import date, datetime, timezone
from pathlib import Path

try:
    import paramiko
except ImportError as exc:  # pragma: no cover
    raise SystemExit("paramiko não está instalado.") from exc


TABLES = {
    "users": '"Users" u JOIN test_users t ON t."Id" = u."Id"',
    "addresses": '"Addresses" a JOIN test_users t ON t."Id" = a."UserId"',
    "book_requests": '"BookUser" bu JOIN test_users t ON t."Id" = bu."UserId"',
    "downloads": '"BookDownloadEvents" e JOIN test_users t ON t."Id" = e."UserId"',
    "release_interests": '"BookReleaseInterests" i JOIN test_users t ON t."Id" = i."UserId"',
    "access_history": '"AccessHistories" h JOIN test_users t ON t."Id" = h."UserId"',
    "books_backup": '"BooksBackup" b JOIN test_users t ON t."Id" = b."UserId"',
    "onboarding_journeys": '"OnboardingJourneys" j JOIN test_users t ON t."Id" = j."UserId"',
    "onboarding_deliveries": '"OnboardingEmailDeliveries" d JOIN "OnboardingJourneys" j ON j."Id" = d."OnboardingJourneyId" JOIN test_users t ON t."Id" = j."UserId"',
    "onboarding_clicks": '"OnboardingEmailClicks" c JOIN "OnboardingEmailDeliveries" d ON d."Id" = c."OnboardingEmailDeliveryId" JOIN "OnboardingJourneys" j ON j."Id" = d."OnboardingJourneyId" JOIN test_users t ON t."Id" = j."UserId"',
    "audit_logs": '"EFLogs" l JOIN test_users t ON l."UserId" = t."Id" OR (l."EntityName" = \'User\' AND l."EntityId" = t."Id")',
    "mail_bounces": '"MailBounces" b JOIN test_users t ON lower(b."Email") = lower(t."Email")',
}


def parse_env(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        values[key.strip()] = value
    return values


def required(values: dict[str, str], key: str) -> str:
    value = values.get(key, "").strip()
    if not value:
        raise SystemExit(f"Variável obrigatória ausente no .env: {key}")
    return value


def sql_literal(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def since_utc(raw: str) -> str:
    try:
        if len(raw) == 10:
            parsed = datetime.combine(date.fromisoformat(raw), datetime.min.time(), tzinfo=timezone.utc)
        else:
            parsed = datetime.fromisoformat(raw.replace("Z", "+00:00"))
            if parsed.tzinfo is None:
                raise ValueError("sem fuso")
            parsed = parsed.astimezone(timezone.utc)
    except ValueError as exc:
        raise SystemExit("--since deve ser YYYY-MM-DD ou timestamp ISO com fuso (ex.: 2026-12-09T00:00:00Z).") from exc
    return parsed.strftime("%Y-%m-%d %H:%M:%S+00")


def protected_emails(env: dict[str, str]) -> list[str]:
    raw = required(env, "SHAREBOOK_TEST_CLEANUP_PROTECTED_EMAILS")
    emails = [email.strip().lower() for email in raw.split(",") if email.strip()]
    if not emails:
        raise SystemExit("SHAREBOOK_TEST_CLEANUP_PROTECTED_EMAILS não pode ficar vazio.")
    return emails


def raffa_test_email_pattern(env: dict[str, str]) -> str:
    pattern = required(env, "SHAREBOOK_TEST_CLEANUP_RAFFA_TEST_EMAIL_PATTERN").lower()
    if len(pattern) < 8 or "%" not in pattern or "+" not in pattern or "@" not in pattern:
        raise SystemExit("SHAREBOOK_TEST_CLEANUP_RAFFA_TEST_EMAIL_PATTERN deve ser um padrão LIKE de alias de e-mail.")
    return pattern


def target_sql(since: str | None, selector: str, protected: list[str]) -> str:
    excluded = ", ".join(sql_literal(email) for email in protected)
    conditions = [selector, f'lower(u."Email") NOT IN ({excluded})']
    if since:
        conditions.insert(0, f'u."CreationDate" >= TIMESTAMPTZ {sql_literal(since)}')
    return (
        'SELECT u."Id", u."Email" FROM "Users" u '
        "WHERE " + " AND ".join(conditions)
    )


def matching_target_sql(since: str, matches: list[str], protected: list[str]) -> str:
    clauses = []
    for match in matches:
        pattern = sql_literal("%" + match + "%")
        clauses.append(f'(u."Name" ILIKE {pattern} OR u."Email" ILIKE {pattern})')
    return target_sql(since, "(" + " OR ".join(clauses) + ")", protected)


def raffa_tests_target_sql(since: str | None, pattern: str, protected: list[str]) -> str:
    return target_sql(since, f'lower(u."Email") LIKE {sql_literal(pattern)}', protected)


def counts_sql() -> str:
    parts = [f'(SELECT count(*) FROM {source}) AS {name}' for name, source in TABLES.items()]
    parts += [
        '(SELECT count(*) FROM "Books" b JOIN test_users t ON t."Id" = b."UserId") AS owned_books',
        '(SELECT count(*) FROM "MeetupParticipants" m JOIN test_users t ON lower(m."Email") = lower(t."Email")) AS meetup_participants',
    ]
    return "SELECT " + ",\n       ".join(parts) + ";"


def dry_run_sql(target: str) -> str:
    return f"""BEGIN;
CREATE TEMP TABLE test_users ON COMMIT DROP AS {target};
SELECT 'preview' AS stage, * FROM ({counts_sql()[:-1]}) summary;
COMMIT;"""


def delete_sql(target: str) -> str:
    return f"""BEGIN;
CREATE TEMP TABLE test_users ON COMMIT DROP AS {target};
DO $$
BEGIN
  IF EXISTS (SELECT 1 FROM "Books" b JOIN test_users t ON t."Id" = b."UserId") THEN
    RAISE EXCEPTION 'Escopo contém livro doado; interrompido para não apagar vínculos de outras pessoas.';
  END IF;
  IF EXISTS (SELECT 1 FROM "MeetupParticipants" m JOIN test_users t ON lower(m."Email") = lower(t."Email")) THEN
    RAISE EXCEPTION 'Escopo contém participante de meetup; interrompido para revisão manual.';
  END IF;
END $$;
SELECT 'before' AS stage, * FROM ({counts_sql()[:-1]}) summary;
DELETE FROM "OnboardingEmailClicks" c
USING "OnboardingEmailDeliveries" d, "OnboardingJourneys" j, test_users t
WHERE c."OnboardingEmailDeliveryId" = d."Id" AND d."OnboardingJourneyId" = j."Id" AND j."UserId" = t."Id";
DELETE FROM "OnboardingEmailDeliveries" d
USING "OnboardingJourneys" j, test_users t
WHERE d."OnboardingJourneyId" = j."Id" AND j."UserId" = t."Id";
DELETE FROM "OnboardingJourneys" j USING test_users t WHERE j."UserId" = t."Id";
DELETE FROM "BookDownloadEvents" e USING test_users t WHERE e."UserId" = t."Id";
DELETE FROM "BookReleaseInterests" i USING test_users t WHERE i."UserId" = t."Id";
DELETE FROM "BookUser" bu USING test_users t WHERE bu."UserId" = t."Id";
DELETE FROM "AccessHistories" h USING test_users t WHERE h."UserId" = t."Id";
DELETE FROM "BooksBackup" b USING test_users t WHERE b."UserId" = t."Id";
DELETE FROM "MailBounces" b USING test_users t WHERE lower(b."Email") = lower(t."Email");
DELETE FROM "EFLogs" l USING test_users t
WHERE l."UserId" = t."Id" OR (l."EntityName" = 'User' AND l."EntityId" = t."Id");
DELETE FROM "Addresses" a USING test_users t WHERE a."UserId" = t."Id";
DELETE FROM "Users" u USING test_users t WHERE u."Id" = t."Id";
SELECT 'after' AS stage, * FROM ({counts_sql()[:-1]}) summary;
COMMIT;"""


def remote_psql(env: dict[str, str], sql: str) -> tuple[str, str, int]:
    ssh_host = required(env, "VPS_HOSTGATOR_SSH_HOST")
    ssh_user = required(env, "VPS_HOSTGATOR_SSH_USER")
    ssh_password = required(env, "VPS_HOSTGATOR_SSH_PASSWORD")
    ssh_port = int(env.get("VPS_HOSTGATOR_SSH_PORT", "22"))
    pg_db = required(env, "SHAREBOOK_PROD_PG_RW_DATABASE")

    encoded = base64.b64encode(sql.encode("utf-8")).decode("ascii")
    psql = (
        f"docker exec \"$container\" psql -U postgres -d {shlex.quote(pg_db)} "
        "-v ON_ERROR_STOP=1 -P pager=off --csv -t "
        f"-c \"$(printf '%s' {shlex.quote(encoded)} | base64 -d)\""
    )
    command = (
        "container=$(docker ps --filter ancestor=postgres:17-alpine --format '{{.Names}}' | head -n1); "
        "test -n \"$container\" || { echo 'Postgres da aplicação não encontrado.' >&2; exit 1; }; "
        + psql
    )

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(hostname=ssh_host, port=ssh_port, username=ssh_user, password=ssh_password,
                   timeout=15, banner_timeout=15, auth_timeout=15)
    try:
        _, stdout, stderr = client.exec_command(command, timeout=60)
        out = stdout.read().decode("utf-8", errors="replace")
        err = stderr.read().decode("utf-8", errors="replace")
        return out, err, stdout.channel.recv_exit_status()
    finally:
        client.close()


def print_counts(output: str) -> None:
    columns = ["stage", *TABLES.keys(), "owned_books", "meetup_participants"]
    rows = [row for row in csv.reader(io.StringIO(output)) if len(row) > 1]
    if not rows:
        print("Nenhuma contagem retornada.")
        return
    for row in rows:
        if len(row) != len(columns):
            raise SystemExit("Resposta inesperada da consulta de contagens; nenhuma remoção foi confirmada.")
        values = dict(zip(columns, row, strict=True))
        stage = values.pop("stage")
        print(f"{stage}:")
        print("  " + ", ".join(f"{key}={value}" for key, value in values.items()))


def main() -> int:
    parser = argparse.ArgumentParser(description="Prévia e remoção transacional de usuários de teste recentes.")
    parser.add_argument("--since", help="Data inicial UTC: YYYY-MM-DD ou ISO com fuso. Obrigatória com --match.")
    selector = parser.add_mutually_exclusive_group(required=True)
    selector.add_argument("--match", action="append",
                          help="Trecho que deve constar no nome ou e-mail. Repita para alternativas.")
    selector.add_argument("--raffa-tests", action="store_true",
                          help="Seleciona somente aliases de teste configurados no .env privado.")
    parser.add_argument("--yes", action="store_true", help="Executa a remoção; sem esta opção só faz prévia.")
    parser.add_argument("--env-file", default=str(Path(__file__).resolve().parents[4] / ".env"))
    args = parser.parse_args()

    env = parse_env(Path(args.env_file))
    protected = protected_emails(env)
    if args.raffa_tests:
        target = raffa_tests_target_sql(
            since_utc(args.since) if args.since else None,
            raffa_test_email_pattern(env),
            protected,
        )
    else:
        matches = [value.strip() for value in args.match if value.strip()]
        if not args.since:
            raise SystemExit("--since é obrigatório ao usar --match.")
        if not matches:
            raise SystemExit("Informe ao menos um --match não vazio.")
        if any(len(value) < 3 for value in matches):
            raise SystemExit("Cada --match precisa ter ao menos 3 caracteres.")
        target = matching_target_sql(since_utc(args.since), matches, protected)
    sql = delete_sql(target) if args.yes else dry_run_sql(target)
    out, err, code = remote_psql(env, sql)
    if out:
        print_counts(out)
    if err:
        print(err, file=sys.stderr)
    if code:
        return code
    if args.yes:
        print("Remoção concluída em uma única transação.")
    else:
        print("Prévia concluída. Revise as contagens e repita com --yes para remover.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
