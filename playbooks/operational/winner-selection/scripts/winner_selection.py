#!/usr/bin/env python
from __future__ import annotations
import sys
from pathlib import Path

# Resolve shared production modules after playbook colocation.
_AGENT_ROOT = next((p for p in Path(__file__).resolve().parents if (p / "AGENTS.md").exists()), None)
if _AGENT_ROOT:
    sys.path.insert(0, str(_AGENT_ROOT / "playbooks" / "_shared" / "scripts"))
    sys.path.insert(0, str(_AGENT_ROOT / "playbooks" / "_shared" / "scripts" / "production"))


import argparse
import hashlib
import json
import re
import socket
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[4]
PRODUCTION_SCRIPTS = REPO_ROOT / "scripts" / "production"
sys.path.insert(0, str(PRODUCTION_SCRIPTS))

from sharebook_prod_auth import (  # noqa: E402
    API_BASE,
    SSL_CONTEXT,
    ApiHttpError,
    auth_headers,
    get_token,
    load_env,
    request_json,
)


BOOK_READY_FOR_SELECTION = "AwaitingDonorDecision"
REQUEST_ACTIVE = "WaitingAction"
BOOK_AFTER_SELECTION = "WaitingSend"
REQUEST_WINNER = "Donated"
SAFE_NICKNAME_RE = re.compile(r"(?i)^Interessado\s+\d+$")

EMAIL_RE = re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b")
URL_RE = re.compile(r"(?i)\b(?:https?://|www\.)\S+")
CEP_RE = re.compile(r"(?i)\bcep\s*[:\-]?\s*\d{5}[\s.-]?\d{3}\b")
PHONE_RE = re.compile(r"(?<!\d)(?:\+?55\s*)?(?:\(?\d{2}\)?\s*)?\d{4,5}[\s.-]?\d{4}(?!\d)")
ADDRESS_LINE_RE = re.compile(
    r"(?im)^.*\b(?:rua|avenida|av\.|travessa|alameda|rodovia)\b.*$"
)
INTRO_NAME_RE = re.compile(
    r"(?i)\b(?:meu nome (?:é|e)|me chamo|me chamou)\s+.{1,80}?"
    r"(?=\s*(?:,|\.|!|\n|\be\s+\d+\s+anos\b|\be\s+sou\b|\bsou\b|"
    r"\btenho\b|\bestou\b|\bgostaria\b|\bquero\b|\bgosto\b|\bentrei\b|"
    r"\bsempre\b))"
)
INTRO_NAME_BROAD_RE = re.compile(
    r"(?i)\b(?:o\s+)?meu nome (?:é|e)\s+[^,.!\n]{1,80}"
)
INTRO_BARE_NAME_RE = re.compile(
    r"(?i)\b(?:o\s+)?meu nome\s+"
    r"[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,4}"
    r"(?=\s*(?:[,.;!?\n]|e\s+(?:tenho|sou|estou|gosto|amo|queria|quero)\b))"
)
SOU_NAME_RE = re.compile(
    r"(?i)\bSou\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,4}"
    r"(?=\s*(?:,\s*(?:tenho|fui|estou|moro|gosto|amo|estudante)\b|"
    r"e\s+(?:tenho|fui|estou|moro|gosto|amo|sou)\b|tenho\b))"
)
SOU_ARTICLE_NAME_RE = re.compile(
    r"(?i:\bsou\s+(?:o|a)\s+)[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,4}"
    r"(?=\s*(?:[,.;!?\n]|\.{2,}|tenho\b|e\s+(?:tenho|sou|estou|gosto|amo|adoro)\b))"
)
ME_CHAMA_NAME_RE = re.compile(
    r"(?i:\b(?:pode\s+)?me\s+(?:chama[oo]\s*,?|chamar\s+de)\s+)"
    r"[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,4}"
    r"(?=\s*(?:[,.;!?\n]|e\s+(?:tenho|sou|estou|gosto|amo)\b))"
)
ME_CHAMO_NAME_RE = re.compile(
    r"(?i:\bme\s+chamo\s*,?\s+)[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,4}"
    r"(?=\s*(?:[,.;!?\n]|e\s+(?:tenho|sou|estou|gosto|amo)\b))"
)
CHAMO_NAME_RE = re.compile(
    r"(?i)\b(?:e\s+)?chamo\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,4}"
    r"(?=\s*(?:[,.;!?\n]|e\s+(?:tenho|sou|estou|gosto|amo)\b))"
)
SOU_LOWERCASE_NAME_RE = re.compile(
    r"\b[Ss]ou\s+[a-zà-ÿ'’-]{2,}(?:\s+[a-zà-ÿ'’-]{2,}){0,2}(?=\s*,)"
)
SOU_LOWERCASE_NAME_WITH_VERB_RE = re.compile(
    r"\b[Ss]ou\s+[a-zà-ÿ'’-]{2,}(?:\s+[a-zà-ÿ'’-]{2,}){0,2}"
    r"(?=\s+(?:tenho|sou|estou|moro|gosto|amo|adoro|queria|quero)\b)"
)
CALLED_NAME_RE = re.compile(
    r"(?i:\b(?:chamad[oa]s?|se chama)\s+)"
    r"[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,4}"
    r"(?=\s*(?:[,.;!?\n]|$))"
)
FAMILY_DOTTED_NAME_RE = re.compile(
    r"(?i:\b(filh[ao])\.?\s*)[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,4}"
    r"(?=\s*(?:[,.;!?\n]|$))"
)
PARA_NAME_RE = re.compile(
    r"(?i:\bpra\s+)[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,4}"
    r"(?=\s*(?:[,.;!?\n]|$))"
)
ODD_ME_NAME_RE = re.compile(
    r"\bme\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,4}(?=\s*[,\.])"
)
NAMED_LOCATION_RE = re.compile(
    r"(?i)\b(?:moro|resido|residente)\s+(?:em|no|na)\s+"
    r"(?!interior\b|zona\s+rural\b)[^,.()\n]{1,80}"
    r"(?:,\s*(?:no|na)\s+[^.()\n]{1,40})?"
)
RESIDENT_NAMED_LOCATION_RE = re.compile(
    r"(?i)\b(?:morador|moradora|habitante)\s+de\s+"
    r"[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+(?:[A-ZÀ-Ý][\wÀ-ÿ'’-]*|d[aeos]|e)){0,6}"
    r"(?:\s+(?:AC|AL|AP|AM|BA|CE|DF|ES|GO|MA|MT|MS|MG|PA|PB|PR|PE|PI|RJ|RN|RS|RO|RR|SC|SP|SE|TO))?"
)
INTERIOR_NAMED_LOCATION_RE = re.compile(
    r"(?i)\b(?:moro|resido|residente)\s+(?:em|no|na)\s+interior\s+d[eo]\s+"
    r"(?!(?:uma?\s+)?zona\s+rural\b)[^,.()\n]{1,80}"
)
ORIGIN_NAMED_LOCATION_RE = re.compile(
    r"(?i)\b(?:sou|vim|venho)\s+de\s+"
    r"[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+(?:[A-ZÀ-Ý][\wÀ-ÿ'’-]*|d[aeos]|e)){0,6}"
    r"(?:,\s*(?:AC|AL|AP|AM|BA|CE|DF|ES|GO|MA|MT|MS|MG|PA|PB|PR|PE|PI|RJ|RN|RS|RO|RR|SC|SP|SE|TO|"
    r"acre|alagoas|amapá|amazonas|bahia|ceará|distrito federal|espírito santo|goiás|maranhão|"
    r"mato grosso|mato grosso do sul|minas gerais|pará|paraíba|paraná|pernambuco|piauí|rio de janeiro|"
    r"rio grande do norte|rio grande do sul|rondônia|roraima|santa catarina|são paulo|sergipe|tocantins))?"
)
REGIONAL_ORIGIN_RE = re.compile(
    r"(?i)\b(?:mineir[oa]|paulista|carioca|capixaba|gaúcha|gaucho|baian[oa]|pernambucan[oa]|"
    r"cearense|paraibana|paraibano|paranaense|catarinense|amazonense|paraense|goiano|maranhense|"
    r"piauiense|alagoan[oa]|sergipan[oa]|potiguar|capixaba|brasiliens[ea])\s+de\s+"
    r"[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+(?:[A-ZÀ-Ý][\wÀ-ÿ'’-]*|d[aeos]|e)){0,6}"
)
INSTITUTION_ACRONYM_RE = re.compile(
    r"(?i:\b(?:universidade|faculdade|colégio|escola|instituição)\s+(?:d[aeo]\s+)?)"
    r"[A-Z]{2,}\b"
)
INSTITUTION_CAMPUS_RE = re.compile(
    r"(?i)\b(?:if[a-z]{1,8}|instituto federal)\s+campus\s+[^,.()\n]{1,80}"
)
ACRONYM_CAMPUS_RE = re.compile(r"(?i)\b[A-Z]{2,}\s+campus\s+[^,.()\n]{1,80}")
DATE_RE = re.compile(r"(?<!\d)\d{1,2}[./-]\d{1,2}[./-]\d{2,4}(?!\d)")
NAMED_CITY_STATE_RE = re.compile(
    r"(?i)\b(?:em|no|na)\s+"
    r"[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,5}?\s+"
    r"(?:AC|AL|AP|AM|BA|CE|DF|ES|GO|MA|MT|MS|MG|PA|PB|PR|PE|PI|RJ|RN|RS|RO|RR|SC|SP|SE|TO)\b"
)
PARENTHESIZED_CITY_STATE_RE = re.compile(
    r"(?i)\(\s*[^()\n]{1,80}?\s+"
    r"(?:AC|AL|AP|AM|BA|CE|DF|ES|GO|MA|MT|MS|MG|PA|PB|PR|PE|PI|RJ|RN|RS|RO|RR|SC|SP|SE|TO)\s*\)"
)
PLACE_AFTER_PREPOSITION_RE = re.compile(
    r"\b(?i:em|no|na|para|pra)\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*"
    r"(?:\s+(?:[A-ZÀ-Ý][\wÀ-ÿ'’-]*|d[aeos]|e)){0,6}"
)
NEIGHBORHOOD_RE = re.compile(r"(?i)\bbairro\s+(?:d[aeo]\s+)?[^,.()\n]{1,80}")
PLACE_AFTER_REDACTED_NEIGHBORHOOD_RE = re.compile(
    r"(bairro \[localidade removida\],\s*)[A-ZÀ-Ý][\wÀ-ÿ'’-]*"
    r"(?:\s+(?:[A-ZÀ-Ý][\wÀ-ÿ'’-]*|d[aeos]|e)){0,6}"
)
ARTISTIC_NAME_RE = re.compile(
    r"(?i)\bnome art[íi]stico\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,4}"
)
BRAZILIAN_STATE_AFTER_REMOVED_LOCATION_RE = re.compile(
    r"(?i)(\[localidade removida\],\s*)"
    r"(?:acre|alagoas|amapá|amazonas|bahia|ceará|distrito federal|espírito santo|"
    r"goiás|maranhão|mato grosso|mato grosso do sul|minas gerais|pará|paraíba|paraná|"
    r"pernambuco|piauí|rio de janeiro|rio grande do norte|rio grande do sul|rondônia|"
    r"roraima|santa catarina|são paulo|sergipe|tocantins)\b"
)
SOU_UNSUPPORTED_NAME_RE = re.compile(
    r"(?i:\b(?:eu\s+)?sou\s+)[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,3}"
    r"(?=\s*[,.;!?…]|\s+(?:e|mas|que|tenho|gosto|conheci|comecei|estou|moro)\b)"
)
CHILD_NAME_RE = re.compile(
    r"(?i)(?:\b(?:filh[oa]s?|crianç[ae]s?|autista)\s+(?:o|a)\s+)"
    r"[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,3}"
)
FAMILY_DESCRIPTION_NAME_RE = re.compile(
    r"(?i)(?:\b(?:filh[oa]s?|crianç[ae]s?|príncipe|princesa|bebê)\b[^,.\n]{0,60},\s*(?:o|a)\s+)"
    r"[A-ZÀ-Ý][\wÀ-ÿ'’-]*(?:\s+[A-ZÀ-Ý][\wÀ-ÿ'’-]*){0,3}"
)
TRAVEL_LOCATION_RE = re.compile(
    r"(?i)\b(?:me\s+)?desloco\s+de\s+[^,.()\n]{1,80}\s+para\s+[^,.()\n]{1,80}"
)
FAMILY_NAME_RE = re.compile(r"\b[A-ZÀ-Ý][\wÀ-ÿ'’-]+\s+(?=de\s+\d{1,3}\b)")
REGIONAL_IDENTITY_RE = re.compile(
    r"(?i)\bjovem\s+escritora\s+[a-zà-ÿ'’-]+"
)
PUBLISHED_WORKS_RE = re.compile(
    r"(?is)\b(?:Obras publicadas|Títulos conhecidos)\s*:\s*.*?"
    r"(?=(?:A saga|Isso me ajuda|Eu planejo|$))"
)
SIGNATURE_RE = re.compile(
    r"(?im)(^\s*(?:Com carinho(?: e gratidão)?|Atenciosamente)[,]?\s*\n)\s*[^\n]+$"
)
ATT_SIGNATURE_RE = re.compile(
    r"(?i)\b(?:att\.?|atenciosamente)\s*[:,-]?\s*"
    r"[^\n]{1,150}\s*$"
)
WORKPLACE_RE = re.compile(
    r"(?i)(?:empresa|trabalho)\s+(?:onde\s+)?(?:trabalho|atuo)\s*"
    r"\([^\n)]{2,100}\)"
)
TRAILING_BARE_NAME_RE = re.compile(
    r"(?m)(?:\n|\A)\s*[A-ZÀ-Ý][\wÀ-ÿ'’-]*"
    r"(?:\s+(?:[A-ZÀ-Ý][\wÀ-ÿ'’-]*|d[aeos]|e)){1,5}\s*\Z"
)


def opaque_code(book_id: str, user_id: str) -> str:
    digest = hashlib.sha256(f"{book_id}:{user_id}".encode("utf-8")).hexdigest()
    return f"P-{digest[:8].upper()}"


def safe_requester_nickname(value: Any, selection_code: str) -> str:
    nickname = str(value or "").strip()
    if SAFE_NICKNAME_RE.fullmatch(nickname):
        return nickname
    return f"Solicitação {selection_code}"


def display_request_text(text: str) -> str:
    """Mirror the request text already shown to the donor in the Sharebook UI."""
    return text or ""


def authenticated_json(
    url: str,
    env_values: dict[str, str],
    *,
    force_refresh: bool = False,
) -> Any:
    token = get_token(env_values, repo_root=REPO_ROOT, force_refresh=force_refresh)
    try:
        return request_json(url, headers=auth_headers(token))
    except ApiHttpError as exc:
        if exc.code != 401 or force_refresh:
            raise
        return authenticated_json(url, env_values, force_refresh=True)


def resolve_book(slug: str) -> dict[str, Any]:
    encoded_slug = urllib.parse.quote(slug, safe="")
    book = request_json(f"{API_BASE}/book/Slug/{encoded_slug}")
    if not isinstance(book, dict) or not book.get("id"):
        raise SystemExit("Livro não encontrado ou resposta inválida.")
    return book


def get_requests(book_id: str, env_values: dict[str, str]) -> list[dict[str, Any]]:
    response = authenticated_json(
        f"{API_BASE}/book/RequestersList/{book_id}", env_values
    )
    if not isinstance(response, list):
        raise SystemExit("RequestersList não retornou uma lista.")
    return response


def prepare(slug: str, include_closed: bool) -> int:
    env_values = load_env(REPO_ROOT)
    book = resolve_book(slug)
    requests = get_requests(book["id"], env_values)

    candidates: list[dict[str, Any]] = []
    for request in requests:
        text = str(request.get("requestText") or "")
        status = str(request.get("status") or "")
        if status == "Canceled" or text.strip().lower().startswith("pedido cancelado"):
            continue
        if not include_closed and status != REQUEST_ACTIVE:
            continue

        selection_code = opaque_code(book["id"], str(request["userId"]))
        candidates.append(
            {
                "nickname": safe_requester_nickname(
                    request.get("requesterNickName"), selection_code
                ),
                "selectionCode": selection_code,
                "requestText": display_request_text(text),
                "hasDonated": int(request.get("totalBooksDonated") or 0) > 0,
                "booksReceived": int(request.get("totalBooksWon") or 0),
            }
        )

    output = {
        "book": {
            "id": book["id"],
            "title": book.get("title"),
            "author": book.get("author"),
            "slug": book.get("slug"),
            "status": book.get("status"),
        },
        "candidateCount": len(candidates),
        "candidates": candidates,
    }
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0


def mutation_once(url: str, token: str, body: dict[str, Any]) -> Any:
    encoded = json.dumps(body, ensure_ascii=False).encode("utf-8")
    headers = {"Content-Type": "application/json", **auth_headers(token)}
    request = urllib.request.Request(url, data=encoded, headers=headers, method="PUT")
    try:
        with urllib.request.urlopen(request, timeout=120, context=SSL_CONTEXT) as response:
            raw = response.read().decode("utf-8")
            return json.loads(raw) if raw else None
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise ApiHttpError(exc.code, url, detail) from exc


def selection_state(
    slug: str,
    code: str,
    env_values: dict[str, str],
) -> dict[str, Any]:
    book = resolve_book(slug)
    requests = get_requests(book["id"], env_values)
    candidate = next(
        (
            request
            for request in requests
            if opaque_code(book["id"], str(request["userId"])) == code
        ),
        None,
    )
    return {
        "book": book,
        "requests": requests,
        "candidate": candidate,
    }


def validated_result(state: dict[str, Any], code: str, api_response: Any) -> dict[str, Any]:
    candidate = state["candidate"]
    requests = state["requests"]
    return {
        "code": code,
        "apiSuccess": api_response.get("success") if isinstance(api_response, dict) else None,
        "successMessage": (
            api_response.get("successMessage") if isinstance(api_response, dict) else None
        ),
        "bookStatus": state["book"].get("status"),
        "winnerRequestStatus": candidate.get("status") if candidate else None,
        "remainingWaitingAction": sum(
            1 for request in requests if request.get("status") == REQUEST_ACTIVE
        ),
    }


def is_complete(result: dict[str, Any]) -> bool:
    return (
        result["bookStatus"] == BOOK_AFTER_SELECTION
        and result["winnerRequestStatus"] == REQUEST_WINNER
        and result["remainingWaitingAction"] == 0
    )


def choose(slug: str, code: str, note: str, confirm: bool) -> int:
    if not confirm:
        raise SystemExit("Escolha não executada: use --confirm após autorização explícita.")

    env_values = load_env(REPO_ROOT)
    before = selection_state(slug, code, env_values)
    book = before["book"]
    candidate = before["candidate"]

    if candidate is None:
        raise SystemExit("Código anônimo não pertence às solicitações deste livro.")

    already_complete = validated_result(before, code, None)
    if is_complete(already_complete):
        already_complete["observedIdempotentState"] = True
        print(json.dumps(already_complete, ensure_ascii=False, indent=2))
        return 0

    if book.get("status") != BOOK_READY_FOR_SELECTION:
        raise SystemExit(f"Status inesperado do livro: {book.get('status')}")
    if candidate.get("status") != REQUEST_ACTIVE:
        raise SystemExit(f"Solicitação não está ativa: {candidate.get('status')}")

    token = get_token(env_values, repo_root=REPO_ROOT)
    url = f"{API_BASE}/book/Donate/{book['id']}"
    body = {"userId": candidate["userId"], "note": note}
    api_response: Any = None

    try:
        api_response = mutation_once(url, token, body)
    except ApiHttpError as exc:
        if exc.code != 401:
            raise
        token = get_token(env_values, repo_root=REPO_ROOT, force_refresh=True)
        api_response = mutation_once(url, token, body)
    except (urllib.error.URLError, TimeoutError, socket.timeout):
        # A mutação pode ter concluído. Não repetir sem observar o estado real.
        pass

    after = selection_state(slug, code, env_values)
    result = validated_result(after, code, api_response)
    if not is_complete(result):
        print(json.dumps(result, ensure_ascii=False, indent=2))
        raise SystemExit("Escolha não pôde ser confirmada; nenhuma repetição automática foi feita.")

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


def self_test() -> int:
    sample = "Pedido original, sem edição — inclusive quebras\n\nde linha."
    if display_request_text(sample) != sample:
        raise SystemExit("O texto apresentado não corresponde ao pedido original.")
    if opaque_code("book", "user") != opaque_code("book", "user"):
        raise SystemExit("Código opaco não é determinístico.")
    if opaque_code("book", "user") == opaque_code("book", "other"):
        raise SystemExit("Código opaco colidiu no autoteste.")
    if safe_requester_nickname("Interessado 12", "P-TESTE") != "Interessado 12":
        raise SystemExit("Apelido anônimo válido foi alterado.")
    if safe_requester_nickname("Nome Real", "P-TESTE") != "Solicitação P-TESTE":
        raise SystemExit("Fallback de apelido inseguro falhou.")
    print("Autoteste concluído com sucesso.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Prepara solicitações da tela de doações e registra ganhador pela API do Sharebook."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    prepare_parser = subparsers.add_parser("prepare")
    prepare_parser.add_argument("--slug", required=True)
    prepare_parser.add_argument("--include-closed", action="store_true")

    choose_parser = subparsers.add_parser("choose")
    choose_parser.add_argument("--slug", required=True)
    choose_parser.add_argument("--code", required=True)
    choose_parser.add_argument("--note", default="")
    choose_parser.add_argument("--confirm", action="store_true")

    subparsers.add_parser("self-test")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.command == "prepare":
        return prepare(args.slug, args.include_closed)
    if args.command == "choose":
        return choose(args.slug, args.code, args.note, args.confirm)
    return self_test()


if __name__ == "__main__":
    raise SystemExit(main())
