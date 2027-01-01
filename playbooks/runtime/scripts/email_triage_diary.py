#!/usr/bin/env python3
"""Operational Markdown diary for the Sharebook email monitor (OpenClaw Linux)."""

import argparse
from contextlib import contextmanager
from datetime import datetime, date, timedelta
import fcntl
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from zoneinfo import ZoneInfo

DEFAULT = Path(__file__).resolve().parent.parent / "email-triage.diario.md"
BRT = ZoneInfo("America/Sao_Paulo")
HEADER = "# Diário operacional — Email importante\n\n"
COLUMNS = "| Atualização BRT | IDs Gmail | Caso | Estado do fato | Decisão | Andamento |\n|---|---|---|---|---|---|\n"
ID = re.compile(r"[a-f0-9]{12,32}")
KEY = re.compile(r"[a-z0-9][a-z0-9:_-]{0,78}")
KINDS = {"ignorar":"fechado", "alertar":"preparado", "incidente":"pendente", "rastreio":"pendente", "importado":"fechado"}
STATUS = {"fechado","preparado","aberto","pendente","encaminhado"}


def token(value, kind):
    if not isinstance(value, str) or not kind.fullmatch(value):
        raise ValueError("identificador inválido")
    return value


class Diary:
    def __init__(self, path, today):
        self.path, self.today = path, today
        self.last_clean = "-"
        self.rows = []
        if path.exists():
            raw = path.read_text()
            head, table = raw.split(COLUMNS, 1)
            if not head.startswith(HEADER + "Limpeza: ") or not head.endswith("\n\n"):
                raise ValueError("diário inválido; preserve o arquivo")
            self.last_clean = head[len(HEADER + "Limpeza: "):].strip()
            if self.last_clean != "-":
                date.fromisoformat(self.last_clean)
            for line in table.splitlines():
                if not line.startswith("| ") or not line.endswith(" |"):
                    raise ValueError("linha inválida; preserve o arquivo")
                day, ids, key, state, kind, status = line[2:-2].split(" | ")
                date.fromisoformat(day)
                ids = [token(i, ID) for i in ids.split(",")]
                if kind not in KINDS or status not in STATUS:
                    raise ValueError("andamento inválido")
                self.rows.append([day, ids, token(key, KEY), token(state, KEY), kind, status])

    def seen(self):
        return sorted({i for _, ids, *_ in self.rows for i in ids})

    def record(self, items):
        seen, accepted = set(self.seen()), []
        for item in items:
            kind = item["decisao"]
            if kind not in KINDS:
                raise ValueError("decisão inválida")
            msg_id = token(item["id"], ID)
            if msg_id in seen:
                continue
            if kind in ("incidente", "rastreio") and not item.get("caso"):
                raise ValueError("um encaminhamento precisa de chave estável")
            key = token(item.get("caso") or f"mail:{msg_id}", KEY)
            state = token(item.get("estado") or kind, KEY)
            current = next((r for r in self.rows if r[2] == key), None)
            seen.add(msg_id)
            if current:
                current[1].append(msg_id)
                if current[3] == state:
                    continue
                self.rows.remove(current)
                ids = current[1]
            else:
                ids = [msg_id]
            status = "aberto" if kind == "alertar" and item.get("aberto") is True else KINDS[kind]
            self.rows.append([self.today.isoformat(), ids, key, state, kind, status])
            if kind not in ("ignorar", "importado"):
                accepted.append({"id": msg_id, "caso": key, "estado": state, "decisao": kind})
        return accepted

    def set_status(self, key, state, status):
        for row in self.rows:
            if row[2:4] != [key, state]:
                continue
            if row[5] == status:
                return True
            if row[5] not in {"pendente", "encaminhado", "preparado", "aberto"}:
                return False
            row[5] = status
            if status == "fechado":
                row[0] = self.today.isoformat()
            return True
        return False

    def clean(self):
        if self.last_clean != self.today.isoformat():
            limit = self.today - timedelta(days=5)
            self.rows = [r for r in self.rows if r[5] in {"pendente", "encaminhado", "aberto"} or date.fromisoformat(r[0]) > limit]
            self.last_clean = self.today.isoformat()

    def save(self):
        body = "".join("| " + " | ".join((d, ",".join(ids), key, phase, kind, status)) + " |\n"
                       for d, ids, key, phase, kind, status in self.rows)
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=self.path.parent, delete=False) as f:
            tmp = Path(f.name)
            try:
                f.write(HEADER + f"Limpeza: {self.last_clean}\n\n" + COLUMNS + body)
                f.flush()
                os.fsync(f.fileno())
                tmp.replace(self.path)
            finally:
                tmp.unlink(missing_ok=True)


@contextmanager
def lock(path):
    fd = os.open(str(path) + ".lock", os.O_CREAT | os.O_RDWR, 0o600)
    with os.fdopen(fd, "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        yield


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--diario", type=Path, default=DEFAULT)
    a = p.add_subparsers(dest="op", required=True)
    a.add_parser("vistos")
    a.add_parser("registrar", help="grava a triagem concluída; lê lista JSON da entrada")
    a.add_parser("importar", help="importa uma lista JSON de IDs da entrada, sem alertar")
    mark = a.add_parser("marcar")
    mark.add_argument("caso")
    mark.add_argument("estado")
    mark.add_argument("andamento", choices=["encaminhado", "fechado"])
    args = p.parse_args()
    today = datetime.now(BRT).date()
    try:
        with lock(args.diario):
            db = Diary(args.diario, today)
            if args.op == "vistos":
                pending = [{"id": r[1][-1], "caso": r[2], "estado": r[3], "decisao": r[4]}
                           for r in db.rows if r[5] == "pendente"]
                data = {"vistos": db.seen(), "pendentes": pending}
            elif args.op == "marcar":
                if not db.set_status(args.caso, args.estado, args.andamento):
                    raise ValueError("caso ou estado não corresponde ao diário")
                db.save()
                data = {"ok": True}
            else:
                items = json.load(sys.stdin)
                if not isinstance(items, list):
                    raise ValueError("a entrada deve ser uma lista")
                if args.op == "importar":
                    items = [{"id": i, "decisao": "importado"} for i in items]
                data = {"novos": db.record(items)}
                if args.op == "registrar":
                    db.clean()
                db.save()
            print(json.dumps(data, ensure_ascii=False))
    except (KeyError, TypeError, ValueError, OSError) as exc:
        p.exit(1, f"Diário preservado: {exc}\n")


if __name__ == "__main__":
    main()
