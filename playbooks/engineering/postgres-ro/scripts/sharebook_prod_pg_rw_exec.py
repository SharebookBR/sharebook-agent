#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
import shlex
import subprocess
import sys
from pathlib import Path

try:
    import paramiko
except ImportError as exc:  # pragma: no cover
    raise SystemExit("paramiko não está instalado. Rode: python -m pip install --user paramiko") from exc


def parse_env(path: Path) -> dict[str, str]:
    data: dict[str, str] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        value = v.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        data[k.strip()] = value
    return data


def req(env: dict[str, str], key: str) -> str:
    val = env.get(key, "").strip()
    if not val:
        raise SystemExit(f"Variável obrigatória ausente no .env: {key}")
    return val


def build_remote_psql_command(
    database: str,
    user: str,
    sql: str,
    csv: bool,
    tuples_only: bool,
) -> str:
    psql_parts = [
        "psql", "-U", user, "-d", database,
        "-v", "ON_ERROR_STOP=1",
        "-P", "pager=off",
    ]
    if csv:
        psql_parts.append("--csv")
    if tuples_only:
        psql_parts.append("-t")
    psql_parts += ["-c", sql]
    psql_command = " ".join(shlex.quote(part) for part in psql_parts)
    return (
        "container=$(docker ps --filter ancestor=postgres:17-alpine "
        "--format '{{.Names}}' | head -n 1); "
        "test -n \"$container\" || { echo 'Postgres da aplicação não encontrado.' >&2; exit 1; }; "
        f"docker exec \"$container\" {psql_command}"
    )


def run_ssh_fallback(
    env: dict[str, str],
    database: str,
    user: str,
    sql: str,
    csv: bool,
    tuples_only: bool,
) -> int:
    host = req(env, "VPS_HOSTGATOR_SSH_HOST")
    ssh_user = req(env, "VPS_HOSTGATOR_SSH_USER")
    ssh_password = req(env, "VPS_HOSTGATOR_SSH_PASSWORD")
    port = int(env.get("VPS_HOSTGATOR_SSH_PORT", "22"))
    command = build_remote_psql_command(database, user, sql, csv, tuples_only)

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        hostname=host,
        port=port,
        username=ssh_user,
        password=ssh_password,
        timeout=15,
        banner_timeout=15,
        auth_timeout=15,
    )
    try:
        _, stdout, stderr = client.exec_command(command, timeout=60)
        out = stdout.read().decode("utf-8", errors="replace")
        err = stderr.read().decode("utf-8", errors="replace")
        if out:
            print(out.rstrip())
        if err:
            print(err.rstrip(), file=sys.stderr)
        return stdout.channel.recv_exit_status()
    finally:
        client.close()


def main() -> int:
    ap = argparse.ArgumentParser(description="Executa SQL RW no Postgres de produção (uso explícito e controlado).")
    ap.add_argument("--env-file", default=str(next((p / ".env" for p in Path(__file__).resolve().parents if (p / "AGENTS.md").exists()), Path(".env"))))
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--sql")
    src.add_argument("--sql-file")
    ap.add_argument("--csv", action="store_true", help="Saída em CSV (útil para SELECT de verificação).")
    ap.add_argument("--tuples-only", action="store_true")
    ap.add_argument("--no-transaction", action="store_true", help="Não envolver em BEGIN/COMMIT.")
    ap.add_argument(
        "--ssh-fallback",
        action="store_true",
        help="Se a conexão RW direta falhar, executa o mesmo SQL via SSH dentro do container Postgres.",
    )
    ap.add_argument("--yes", action="store_true", help="Confirma execução sem prompt interativo.")
    args = ap.parse_args()

    env_path = Path(args.env_file)
    if not env_path.exists():
        raise SystemExit(f"Arquivo .env não encontrado: {env_path}")

    envf = parse_env(env_path)
    host = req(envf, "SHAREBOOK_PROD_PG_RW_HOST")
    port = req(envf, "SHAREBOOK_PROD_PG_RW_PORT")
    db = req(envf, "SHAREBOOK_PROD_PG_RW_DATABASE")
    user = req(envf, "SHAREBOOK_PROD_PG_RW_USER")
    password = req(envf, "SHAREBOOK_PROD_PG_RW_PASSWORD")

    if args.sql_file:
        sql = Path(args.sql_file).read_text(encoding="utf-8")
    else:
        sql = args.sql or ""

    if not sql.strip():
        raise SystemExit("SQL vazio.")

    final_sql = sql if args.no_transaction else f"BEGIN;\n{sql.strip()}\nCOMMIT;"

    if not args.yes:
        print("⚠️  Você está prestes a executar SQL RW em produção.")
        print("Host:", host)
        print("DB:", db)
        print("User:", user)
        print("\nPrévia (primeiros 300 chars):")
        print(final_sql[:300])
        ans = input("\nDigite 'SIM' para continuar: ").strip()
        if ans != "SIM":
            print("Abortado.")
            return 1

    cmd = [
        "psql",
        "-h", host,
        "-p", port,
        "-d", db,
        "-U", user,
        "-v", "ON_ERROR_STOP=1",
        "-P", "pager=off",
        "-c", final_sql,
    ]
    if args.csv:
        cmd.append("--csv")
    if args.tuples_only:
        cmd.append("-t")

    proc_env = os.environ.copy()
    proc_env["PGPASSWORD"] = password

    completed = subprocess.run(cmd, env=proc_env)
    if completed.returncode == 0 or not args.ssh_fallback:
        return completed.returncode

    print("Conexão RW direta falhou; usando fallback SSH controlado.", file=sys.stderr)
    return run_ssh_fallback(
        envf,
        db,
        user,
        final_sql,
        args.csv,
        args.tuples_only,
    )


if __name__ == "__main__":
    sys.exit(main())
