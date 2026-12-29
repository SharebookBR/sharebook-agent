#!/usr/bin/env python
from __future__ import annotations
import sys
from pathlib import Path

# Resolve shared operational modules after playbook colocation.
_AGENT_ROOT = next((p for p in Path(__file__).resolve().parents if (p / "AGENTS.md").exists()), None)
if _AGENT_ROOT:
    sys.path.insert(0, str(_AGENT_ROOT / "playbooks" / "_shared" / "scripts"))
    sys.path.insert(0, str(_AGENT_ROOT / "playbooks" / "_shared" / "scripts" / "production"))


import argparse
import base64
import json
import re
import unicodedata
from datetime import datetime
from pathlib import Path
from typing import Any
from urllib.parse import quote

from sharebook_prod_auth import (
    API_BASE,
    ApiHttpError,
    auth_headers,
    get_token,
    load_env,
    request_json,
)


def read_utf8_text(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8-sig")


def infer_image_url(book: dict[str, Any] | None) -> dict[str, Any] | None:
    if not book:
        return book
    if book.get("imageUrl") or not book.get("imageSlug"):
        return book

    enriched = dict(book)
    public_api_base = API_BASE.removesuffix("/api")
    enriched["imageUrl"] = f"{public_api_base}/Images/Books/{book['imageSlug']}"
    return enriched


def get_categories(token: str) -> list[dict[str, Any]]:
    payload = request_json(f"{API_BASE}/Category", headers=auth_headers(token))
    return payload["items"]


def normalize_category_alias(category_name: str) -> str:
    normalized = category_name.strip().lower()
    aliases = {
        "poesia": "artes",
        "poema": "artes",
        "poemas": "artes",
        "romance": "amor",
        "amor": "amor",
        "informática": "tecnologia",
        "informatica": "tecnologia",
        "tecnologia": "tecnologia",
    }
    return aliases.get(normalized, normalized)


def resolve_category_id(token: str, category_name: str | None, category_id: str | None) -> str:
    if category_id:
        return category_id
    if not category_name:
        raise SystemExit("Informe --category-id ou --category-name.")
    categories = get_categories(token)
    normalized = normalize_category_alias(category_name)
    for item in categories:
        if item["name"].strip().lower() == normalized:
            return item["id"]
    available = ", ".join(sorted(item["name"] for item in categories))
    raise SystemExit(f"Categoria nao encontrada: {category_name}. Disponiveis: {available}")


def get_books(token: str) -> list[dict[str, Any]]:
    payload = request_json(f"{API_BASE}/Book/1/9999", headers=auth_headers(token))
    return payload["items"]


def get_book_by_id(token: str, book_id: str) -> dict[str, Any] | None:
    try:
        return infer_image_url(
            request_json(f"{API_BASE}/Book/{book_id}", headers=auth_headers(token))
        )
    except ApiHttpError as exc:
        if exc.code == 404:
            return None
        raise


def get_public_book_by_slug(slug: str | None) -> dict[str, Any] | None:
    if not slug:
        return None
    try:
        return request_json(f"{API_BASE}/Book/Slug/{quote(slug, safe='')}")
    except ApiHttpError as exc:
        if exc.code == 404:
            return None
        raise


def normalize_match_text(value: str | None) -> str:
    return " ".join((value or "").strip().casefold().split())


def normalize_loose_title(value: str | None) -> str:
    text = normalize_match_text(value)
    text = re.sub(r"\([^)]*\)", " ", text)
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return " ".join(text.split())


def full_search_books(criteria: str, page: int = 1, items: int = 100) -> list[dict[str, Any]]:
    encoded_criteria = quote(criteria, safe="")
    payload = request_json(f"{API_BASE}/Book/FullSearch/{encoded_criteria}/{page}/{items}")
    return payload.get("items") or []


def _is_title_variant(title_a: str | None, title_b: str | None) -> bool:
    loose_a = normalize_loose_title(title_a)
    loose_b = normalize_loose_title(title_b)
    if not loose_a or not loose_b:
        return False
    if loose_a == loose_b:
        return True
    if len(loose_a) >= 8 and len(loose_b) >= 8 and (loose_a in loose_b or loose_b in loose_a):
        return True
    return False


def find_exact_book(
    token: str, title: str, author: str, book_type: str | None = None
) -> dict[str, Any] | None:
    del token  # token mantido na assinatura por compatibilidade com chamadas existentes.
    normalized_title = normalize_match_text(title)
    normalized_author = normalize_match_text(author)

    candidates = full_search_books(title, page=1, items=100)
    if not candidates:
        candidates = full_search_books(author, page=1, items=100)

    exact_matches = [
        item
        for item in candidates
        if normalize_match_text(item.get("title")) == normalized_title
        and normalize_match_text(item.get("author")) == normalized_author
        and (book_type is None or item.get("type") == book_type)
    ]
    if exact_matches:
        exact_matches.sort(key=lambda item: item["creationDate"], reverse=True)
        return infer_image_url(exact_matches[0])

    similar_matches = [
        item
        for item in candidates
        if normalize_match_text(item.get("author")) == normalized_author
        and (book_type is None or item.get("type") == book_type)
        and _is_title_variant(item.get("title"), title)
    ]
    if not similar_matches:
        return None

    similar_matches.sort(key=lambda item: item["creationDate"], reverse=True)
    match = infer_image_url(similar_matches[0])
    if match is None:
        return None
    enriched = dict(match)
    enriched["matchKind"] = "similar"
    return enriched


def find_exact_book_admin(
    token: str, title: str, author: str, book_type: str | None = None
) -> dict[str, Any] | None:
    """Localiza livro na listagem administrativa (todos os status).

    FullSearch (/Book/FullSearch) só retorna livros Available; um livro
    recém-criado está WaitingApproval e não aparece. A listagem /Book/{page}/{items}
    retorna todos os status, então é a fonte correta para localizar o livro logo
    após o cadastro.
    """
    normalized_title = normalize_match_text(title)
    normalized_author = normalize_match_text(author)

    candidates = [
        item
        for item in get_books(token)
        if normalize_match_text(item.get("title")) == normalized_title
        and normalize_match_text(item.get("author")) == normalized_author
        and (book_type is None or item.get("type") == book_type)
    ]
    if not candidates:
        return None

    candidates.sort(key=lambda item: item.get("creationDate") or "", reverse=True)
    return candidates[0]


def search_admin_books(token: str, criteria: str) -> list[dict[str, Any]]:
    """Busca por texto na listagem administrativa, inclusive livros pendentes."""
    normalized_criteria = normalize_loose_title(criteria)
    if not normalized_criteria:
        raise SystemExit("Informe um criterio de busca nao vazio.")

    matches = [
        item
        for item in get_books(token)
        if normalized_criteria in normalize_loose_title(item.get("title"))
        or normalized_criteria in normalize_loose_title(item.get("author"))
    ]
    return sorted(matches, key=lambda item: item.get("creationDate") or "", reverse=True)


def delete_book(token: str, book_id: str) -> Any:
    return request_json(f"{API_BASE}/Book/{book_id}", method="DELETE", headers=auth_headers(token))


def add_admin_note(token: str, book_id: str, note: str) -> dict[str, Any]:
    """Acrescenta um comentário administrativo e devolve o livro antes e depois."""
    before = get_book_by_id(token, book_id)
    if not before:
        raise SystemExit(f"Livro nao encontrado para comentario administrativo. ID: {book_id}")

    response = request_json(
        f"{API_BASE}/Book/AddAdminNotes",
        method="POST",
        body={"BookId": book_id, "AdminNotes": note},
        headers=auth_headers(token),
    )

    after = get_book_by_id(token, book_id)
    if not after:
        raise SystemExit(f"Livro nao encontrado apos comentario administrativo. ID: {book_id}")
    return {"book_before": before, "response": response, "book": after}


RELEASE_DATE_HELP = (
    "Data de liberacao YYYY-MM-DD (fuso de Sao Paulo). Futura = livro fica 'Em breve' "
    "(Scheduled) e o job das 7h libera no dia. Vazia = disponivel ao aprovar."
)


def parse_release_date(value: str | None) -> str | None:
    """Valida YYYY-MM-DD (data em São Paulo). Data futura agenda livro físico ou digital."""
    if not value:
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%d").date().isoformat()
    except ValueError:
        raise SystemExit(f"--release-date invalida: {value!r}. Use YYYY-MM-DD (ex: 2026-11-15).")


def parse_choose_date(value: str | None) -> str | None:
    """Converte a data de decisão no início do dia de São Paulo (03:00 UTC)."""
    if not value:
        return None
    try:
        return f"{datetime.strptime(value, '%Y-%m-%d').date().isoformat()}T03:00:00Z"
    except ValueError:
        raise SystemExit(f"--choose-date invalida: {value!r}. Use YYYY-MM-DD (ex: 2026-11-15).")


def approve_book(
    token: str,
    book_id: str,
    release_date: str | None = None,
    choose_date: str | None = None,
) -> Any:
    """Aprova o livro. Com release_date futura, o livro fica Scheduled ("Em breve") até a data;
    sem data (ou data de hoje/passada), vai direto para Available."""
    body: dict[str, Any] = {"ChooseDate": choose_date}
    if release_date:
        body["ReleaseDate"] = release_date
    return request_json(
        f"{API_BASE}/Book/Approve/{book_id}",
        method="POST",
        body=body,
        headers=auth_headers(token),
    )


def reject_book(token: str, book_id: str, reason: str) -> Any:
    """Reprova uma doação pendente e registra o motivo para a pessoa doadora."""
    normalized_reason = reason.strip()
    if not normalized_reason:
        raise SystemExit("Informe um motivo não vazio para a reprovação.")
    if len(normalized_reason) > 2000:
        raise SystemExit("O motivo da reprovação pode ter no máximo 2000 caracteres.")
    return request_json(
        f"{API_BASE}/Book/Reject/{book_id}",
        method="POST",
        body={"Reason": normalized_reason},
        headers=auth_headers(token),
    )


def inform_tracking_number(token: str, book_id: str, tracking_number: str) -> dict[str, Any]:
    """Registra o rastreio pela API, sem repetir uma mutação de resultado ambíguo."""
    normalized = tracking_number.strip()
    if not re.fullmatch(r"[A-Za-z0-9-]{5,100}", normalized):
        raise SystemExit("Codigo de rastreio invalido: use 5 a 100 letras, numeros ou hifens.")

    before = get_book_by_id(token, book_id)
    if not before:
        raise SystemExit(f"Livro nao encontrado. ID: {book_id}")

    current_number = str(before.get("trackingNumber") or "").strip()
    current_status = before.get("status")
    if current_number == normalized and current_status == "Sent":
        return {"book": before, "already_registered": True}
    if current_number:
        raise SystemExit("O livro ja tem outro codigo de rastreio; nenhuma alteracao foi feita.")
    if current_status != "WaitingSend":
        raise SystemExit(
            f"Estado inesperado do livro ({current_status!r}); esperado 'WaitingSend'. Nenhuma alteracao foi feita."
        )

    try:
        request_json(
            f"{API_BASE}/Book/InformTrackingNumber/{book_id}",
            method="POST",
            body={"TrackingNumber": normalized},
            headers=auth_headers(token),
            retry_transient=False,
        )
    except Exception as exc:
        # A resposta pode ter se perdido depois de a API persistir e notificar.
        after_ambiguous = get_book_by_id(token, book_id)
        if (
            after_ambiguous
            and after_ambiguous.get("status") == "Sent"
            and str(after_ambiguous.get("trackingNumber") or "").strip() == normalized
        ):
            return {"book": after_ambiguous, "already_registered": False, "response_ambiguous": True}
        raise SystemExit(
            "A API nao confirmou o rastreio; o estado foi relido e nao corresponde ao codigo. "
            "Nao repita automaticamente. Consulte o estado antes de tentar de novo."
        ) from exc

    after = get_book_by_id(token, book_id)
    if (
        not after
        or after.get("status") != "Sent"
        or str(after.get("trackingNumber") or "").strip() != normalized
    ):
        raise SystemExit("A API respondeu, mas a verificacao do estado final falhou. Nao repita automaticamente.")
    return {"book": after, "already_registered": False}


def backfill_book_thumbnails(
    token: str,
    overwrite: bool = False,
    batch_size: int = 50,
) -> dict[str, Any]:
    offset = 0
    summary: dict[str, Any] = {
        "sourceFiles": 0,
        "processed": 0,
        "created": 0,
        "updated": 0,
        "skipped": 0,
        "sourceBytes": 0,
        "thumbnailBytes": 0,
        "failures": [],
        "batches": 0,
    }

    while True:
        payload = request_json(
            f"{API_BASE}/Importer/BookThumbnails/Backfill"
            f"?overwrite={'true' if overwrite else 'false'}"
            f"&offset={offset}&batchSize={batch_size}",
            method="POST",
            headers=auth_headers(token),
        )

        summary["sourceFiles"] = payload.get("sourceFiles", summary["sourceFiles"])
        for key in ("processed", "created", "updated", "skipped", "sourceBytes", "thumbnailBytes"):
            summary[key] += payload.get(key, 0)
        summary["failures"].extend(payload.get("failures") or [])
        summary["batches"] += 1

        if not payload.get("hasMore"):
            return summary

        next_offset = payload.get("nextOffset")
        if not isinstance(next_offset, int) or next_offset <= offset:
            raise SystemExit("Backfill interrompido: a API nao informou um proximo lote valido.")
        offset = next_offset


def _read_synopsis_arg(args: argparse.Namespace, current_synopsis: str) -> str:
    synopsis = getattr(args, "synopsis", None)
    if getattr(args, "synopsis_file", None):
        synopsis = read_utf8_text(args.synopsis_file).strip()
    return current_synopsis if synopsis is None else synopsis


def _read_optional_bytes(path: str | None) -> bytes:
    if not path:
        return b""
    return Path(path).read_bytes()


def parse_max_requests(value: str) -> int:
    try:
        parsed = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("--max-requests deve ser um inteiro maior que zero.") from exc
    if parsed < 1:
        raise argparse.ArgumentTypeError("--max-requests deve ser um inteiro maior que zero.")
    return parsed


def create_book(args: argparse.Namespace, token: str) -> dict[str, Any]:
    title = args.title
    author = args.author
    synopsis = _read_synopsis_arg(args, "")

    existing = find_exact_book(token, title, author, book_type=args.type)
    if existing and args.delete_existing:
        delete_book(token, existing["id"])
        existing = None

    if existing and existing.get("matchKind") != "similar":
        match_kind = existing.get("matchKind")
        reason = "titulo/autor e tipo" if match_kind != "similar" else "titulo similar + mesmo autor e tipo"
        raise SystemExit(
            f"Livro ja existe com {reason}. "
            f"Use --delete-existing para recriar. ID: {existing['id']}"
        )

    category_id = resolve_category_id(token, args.category_name, args.category_id)
    book_type = args.type
    payload = {
        "Title": title,
        "Author": author,
        "CategoryId": category_id,
        "ImageName": Path(args.image_path).name,
        "ImageBytes": base64.b64encode(Path(args.image_path).read_bytes()).decode("ascii"),
        "Synopsis": synopsis,
        "Type": book_type,
    }

    if book_type == "Eletronic":
        if not args.pdf_path:
            raise SystemExit("Informe --pdf-path para livros digitais.")
        payload["PdfBytes"] = base64.b64encode(Path(args.pdf_path).read_bytes()).decode("ascii")
    else:
        if not args.freight_option:
            raise SystemExit("Informe --freight-option para livros físicos.")
        payload["FreightOption"] = args.freight_option

    create_response = request_json(
        f"{API_BASE}/Book",
        method="POST",
        body=payload,
        headers=auth_headers(token),
    )

    # O POST /Book não retorna o ID e cria o livro em WaitingApproval. FullSearch
    # (find_exact_book) só enxerga livros Available, então buscar na listagem
    # administrativa (todos os status) para localizar o recém-criado.
    created = find_exact_book_admin(token, title, author, book_type)
    if not created:
        raise SystemExit("Livro nao encontrado apos o cadastro.")

    result: dict[str, Any] = {"create_response": create_response, "book": infer_image_url(created)}
    if args.approve:
        result["approve_response"] = approve_book(
            token,
            created["id"],
            parse_release_date(args.release_date),
            parse_choose_date(args.choose_date),
        )
        result["book"] = get_book_by_id(token, created["id"])
    return result


def update_book(args: argparse.Namespace, token: str) -> dict[str, Any]:
    current = get_book_by_id(token, args.id)
    if not current:
        raise SystemExit(f"Livro nao encontrado para update. ID: {args.id}")

    title = args.title or current["title"]
    author = args.author or current["author"]
    book_type = args.type or current["type"]
    category_id = (
        resolve_category_id(token, args.category_name, args.category_id)
        if (args.category_name or args.category_id)
        else current["categoryId"]
    )
    synopsis = _read_synopsis_arg(args, current.get("synopsis") or "")
    image_bytes = _read_optional_bytes(getattr(args, "image_path", None))
    pdf_bytes = _read_optional_bytes(getattr(args, "pdf_path", None))
    user_id = current.get("userId") or "00000000-0000-0000-0000-000000000000"

    choose_date = getattr(args, "choose_date", None) or current.get("chooseDate")

    payload: dict[str, Any] = {
        "Id": args.id,
        "Title": title,
        "Author": author,
        "CategoryId": category_id,
        "UserId": user_id,
        "Approved": current.get("status") == "Available",
        "ImageName": Path(args.image_path).name if getattr(args, "image_path", None) else "",
        # Ausência de upload precisa chegar como null. Um array vazio vira byte[0]
        # no ASP.NET e o validador de imagem tenta decodificá-lo como se fosse capa.
        "ImageBytes": base64.b64encode(image_bytes).decode("ascii") if image_bytes else None,
        "Synopsis": synopsis,
        "ChooseDate": choose_date,
        "FreightOption": args.freight_option if args.freight_option is not None else current.get("freightOption"),
        "Type": book_type,
        "PdfBytes": base64.b64encode(pdf_bytes).decode("ascii") if pdf_bytes else None,
        "MaxRequestsOverride": (
            args.max_requests
            if args.max_requests is not None
            else current.get("maxRequestsOverride")
        ),
    }

    update_response = request_json(
        f"{API_BASE}/Book/{args.id}",
        method="PUT",
        body=payload,
        headers=auth_headers(token),
    )

    updated = get_book_by_id(token, args.id)
    if not updated:
        raise SystemExit(f"Livro nao encontrado apos update. ID: {args.id}")

    result: dict[str, Any] = {"update_response": update_response, "book": updated}
    if args.approve:
        result["approve_response"] = approve_book(
            token,
            args.id,
            parse_release_date(args.release_date),
            parse_choose_date(args.choose_date),
        )
        result["book"] = get_book_by_id(token, args.id)
    return result


def swap_book_slugs(args: argparse.Namespace, token: str) -> dict[str, Any]:
    first_before = get_book_by_id(token, args.first_id) or get_public_book_by_slug(args.first_slug)
    second_before = get_book_by_id(token, args.second_id) or get_public_book_by_slug(args.second_slug)
    if not first_before or not second_before:
        raise SystemExit("Um dos livros não foi encontrado para a troca de slug.")
    if first_before.get("slug") == second_before.get("slug"):
        raise SystemExit("Os dois livros já usam o mesmo slug.")

    response = request_json(
        f"{API_BASE}/Book/SwapSlugs",
        method="POST",
        body={
            "FirstBookId": args.first_id,
            "SecondBookId": args.second_id,
            "FirstSlug": args.first_slug,
            "SecondSlug": args.second_slug,
        },
        headers=auth_headers(token),
    )

    first_after = get_book_by_id(token, args.first_id) or get_public_book_by_slug(second_before.get("slug"))
    second_after = get_book_by_id(token, args.second_id) or get_public_book_by_slug(first_before.get("slug"))
    if not first_after or not second_after:
        raise SystemExit("Um dos livros não foi encontrado após a troca de slug.")
    if first_after.get("slug") != second_before.get("slug") or second_after.get("slug") != first_before.get("slug"):
        raise SystemExit("A API respondeu, mas a troca de slugs não foi confirmada.")

    def summary(book: dict[str, Any]) -> dict[str, Any]:
        return {
            "id": book.get("id"),
            "title": book.get("title"),
            "slug": book.get("slug"),
            "status": book.get("status"),
        }

    return {
        "swap_response": response,
        "first_before": summary(first_before),
        "second_before": summary(second_before),
        "first_after": summary(first_after),
        "second_after": summary(second_after),
    }


def find_many_books(token: str, pairs: list[dict[str, str]]) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for pair in pairs:
        title = (pair.get("title") or "").strip()
        author = (pair.get("author") or "").strip()
        match = find_exact_book(token, title, author)
        results.append({"title": title, "author": author, "book": infer_image_url(match)})
    return results


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Opera livros do Sharebook em producao.")
    sub = parser.add_subparsers(dest="command", required=True)

    find_parser = sub.add_parser("find", help="Buscar livro por titulo e autor.")
    find_parser.add_argument("--title", required=True)
    find_parser.add_argument("--author", required=True)
    find_parser.add_argument("--type", choices=["Printed", "Eletronic"])

    find_admin_parser = sub.add_parser(
        "find-admin",
        help="Buscar livro por titulo e autor na listagem administrativa, incluindo pendentes.",
    )
    find_admin_parser.add_argument("--title", required=True)
    find_admin_parser.add_argument("--author", required=True)
    find_admin_parser.add_argument("--type", choices=["Printed", "Eletronic"])

    search_admin_parser = sub.add_parser(
        "search-admin",
        help="Buscar por texto na listagem administrativa, incluindo pendentes.",
    )
    search_admin_parser.add_argument("--criteria", required=True)

    find_many_parser = sub.add_parser("find-many", help="Buscar varios livros com um unico login.")
    find_many_parser.add_argument(
        "--pairs-file",
        required=True,
        help="Arquivo JSON UTF-8 com uma lista de objetos {\"title\":...,\"author\":...}.",
    )

    sub.add_parser("categories", help="Listar categorias disponiveis.")

    delete_parser = sub.add_parser("delete", help="Deletar livro por id.")
    delete_parser.add_argument("--id", required=True)

    admin_note_parser = sub.add_parser("add-admin-note", help="Adicionar comentario administrativo a um livro.")
    admin_note_parser.add_argument("--id", required=True)
    admin_note_parser.add_argument("--note", required=True)

    approve_parser = sub.add_parser("approve", help="Aprovar livro por id.")
    approve_parser.add_argument("--id", required=True)
    approve_parser.add_argument("--release-date", help=RELEASE_DATE_HELP)
    approve_parser.add_argument(
        "--choose-date",
        help="Data de decisão YYYY-MM-DD. Para físico, encerra a vitrine nessa data.",
    )

    reject_parser = sub.add_parser("reject", help="Reprovar doação pendente por id.")
    reject_parser.add_argument("--id", required=True)
    reject_parser.add_argument("--reason", required=True)

    tracking_parser = sub.add_parser(
        "track",
        help="Registrar codigo de rastreio e notificar a pessoa ganhadora pela API.",
    )
    tracking_parser.add_argument("--id", required=True)
    tracking_parser.add_argument("--tracking-number", required=True)

    backfill_parser = sub.add_parser(
        "backfill-thumbnails",
        help="Gerar thumbnails WebP ausentes para as capas existentes.",
    )
    backfill_parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Regenerar tambem thumbnails que ja existem.",
    )
    backfill_parser.add_argument(
        "--batch-size",
        type=int,
        default=50,
        choices=range(1, 201),
        metavar="1..200",
        help="Quantidade de capas processadas por chamada (padrao: 50).",
    )

    create_parser = sub.add_parser("create", help="Cadastrar livro fisico ou digital.")
    create_parser.add_argument("--title", required=True)
    create_parser.add_argument("--author", required=True)
    create_parser.add_argument("--category-name")
    create_parser.add_argument("--category-id")
    create_parser.add_argument("--type", choices=["Printed", "Eletronic"], default="Eletronic")
    synopsis_group = create_parser.add_mutually_exclusive_group(required=True)
    synopsis_group.add_argument("--synopsis")
    synopsis_group.add_argument("--synopsis-file")
    create_parser.add_argument("--image-path", required=True)
    create_parser.add_argument("--pdf-path")
    create_parser.add_argument(
        "--freight-option",
        choices=["City", "State", "Country", "World", "WithoutFreight"],
        help="Obrigatorio para livro fisico.",
    )
    create_parser.add_argument("--approve", action="store_true")
    create_parser.add_argument("--release-date", help=RELEASE_DATE_HELP + " Exige --approve.")
    create_parser.add_argument(
        "--choose-date",
        help="Data de decisão YYYY-MM-DD. Só vale junto com --approve.",
    )
    create_parser.add_argument("--delete-existing", action="store_true")

    update_parser = sub.add_parser("update", help="Atualizar livro existente por id.")
    update_parser.add_argument("--id", required=True)
    update_parser.add_argument("--title")
    update_parser.add_argument("--author")
    update_parser.add_argument("--category-name")
    update_parser.add_argument("--category-id")
    update_parser.add_argument("--type", choices=["Printed", "Eletronic"])
    update_synopsis_group = update_parser.add_mutually_exclusive_group()
    update_synopsis_group.add_argument("--synopsis")
    update_synopsis_group.add_argument("--synopsis-file")
    update_parser.add_argument("--image-path")
    update_parser.add_argument("--pdf-path")
    update_parser.add_argument(
        "--freight-option",
        choices=["City", "State", "Country", "World", "WithoutFreight"],
        help="Opcional para atualizar livro fisico.",
    )
    update_parser.add_argument(
        "--choose-date",
        help="Data de decisao no formato ISO 8601 (ex: 2026-07-16T03:00:00Z).",
    )
    update_parser.add_argument(
        "--max-requests",
        type=parse_max_requests,
        help="Limite individual de pedidos para livro físico (inteiro maior que zero).",
    )
    update_parser.add_argument("--approve", action="store_true")
    update_parser.add_argument("--release-date", help=RELEASE_DATE_HELP + " Exige --approve.")

    swap_slugs_parser = sub.add_parser(
        "swap-slugs",
        help="Trocar apenas os slugs de dois livros existentes.",
    )
    swap_slugs_parser.add_argument("--first-id", required=True)
    swap_slugs_parser.add_argument("--second-id", required=True)
    swap_slugs_parser.add_argument("--first-slug", help="Fallback para livro legado que não responde por ID.")
    swap_slugs_parser.add_argument("--second-slug", help="Fallback para livro legado que não responde por ID.")

    return parser


def require_approve_with_release_date(args: argparse.Namespace) -> None:
    if getattr(args, "release_date", None) and args.command in ("create", "update") and not args.approve:
        raise SystemExit("--release-date so vale junto com --approve (a data e definida na aprovacao).")
    if getattr(args, "choose_date", None) and args.command == "create" and not args.approve:
        raise SystemExit("--choose-date so vale junto com --approve no cadastro.")


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    require_approve_with_release_date(args)

    repo_root = next((p for p in Path(__file__).resolve().parents if (p / "AGENTS.md").exists()), Path.cwd())
    env_values = load_env(repo_root)

    def execute_with_token(token: str) -> Any:
        if args.command == "find":
            return find_exact_book(token, args.title, args.author, book_type=args.type)
        if args.command == "find-admin":
            return find_exact_book_admin(token, args.title, args.author, book_type=args.type)
        if args.command == "search-admin":
            return search_admin_books(token, args.criteria)
        if args.command == "find-many":
            pairs = json.loads(read_utf8_text(args.pairs_file))
            if not isinstance(pairs, list):
                raise SystemExit("--pairs-file deve conter uma lista JSON.")
            return find_many_books(token, pairs)
        if args.command == "categories":
            return get_categories(token)
        if args.command == "delete":
            return delete_book(token, args.id)
        if args.command == "add-admin-note":
            return add_admin_note(token, args.id, args.note)
        if args.command == "approve":
            return approve_book(
                token,
                args.id,
                parse_release_date(args.release_date),
                parse_choose_date(args.choose_date),
            )
        if args.command == "reject":
            return reject_book(token, args.id, args.reason)
        if args.command == "track":
            return inform_tracking_number(token, args.id, args.tracking_number)
        if args.command == "backfill-thumbnails":
            return backfill_book_thumbnails(token, args.overwrite, args.batch_size)
        if args.command == "create":
            return create_book(args, token)
        if args.command == "update":
            return update_book(args, token)
        if args.command == "swap-slugs":
            return swap_book_slugs(args, token)
        raise SystemExit(f"Comando desconhecido: {args.command}")

    token = get_token(env_values, repo_root=repo_root)
    try:
        result = execute_with_token(token)
    except ApiHttpError as exc:
        if exc.code not in {401, 403}:
            raise SystemExit(str(exc)) from exc

        token = get_token(env_values, repo_root=repo_root, force_refresh=True)
        result = execute_with_token(token)

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
