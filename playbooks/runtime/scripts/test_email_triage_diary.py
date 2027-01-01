from datetime import date
from pathlib import Path
import tempfile
import unittest

from email_triage_diary import Diary


def message(i, key, state, decision, **extra):
    return dict(id=f"{i:016x}", caso=key, estado=state, decisao=decision, **extra)


class DiaryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "diario.md"

    def test_same_message_and_same_fact_stay_quiet_after_reload(self):
        first = Diary(self.path, date(2027, 1, 1))
        incident = message(1, "rollbar:3029", "novo-503", "incidente")
        self.assertEqual(len(first.record([incident])), 1)
        first.save()
        second = Diary(self.path, date(2027, 1, 2))
        self.assertEqual(second.record([incident, message(2, "rollbar:3029", "novo-503", "incidente")]), [])
        self.assertEqual(len(second.rows), 1)
        self.assertEqual(second.rows[0][0], "2027-01-01")
        self.assertEqual(len(second.seen()), 2)

    def test_only_material_billing_change_alerts_again(self):
        db = Diary(self.path, date(2027, 1, 1))
        self.assertEqual(len(db.record([message(1, "aws:fatura:2026-12", "emitida", "alertar")])), 1)
        self.assertEqual(len(db.record([message(2, "aws:fatura:2026-12", "pagamento-recusado", "alertar", aberto=True)])), 1)
        self.assertEqual(db.rows[0][5], "aberto")
        self.assertEqual(db.record([message(3, "aws:fatura:2026-12", "pagamento-recusado", "alertar")]), [])

    def test_only_closed_entries_expire_at_five_days(self):
        db = Diary(self.path, date(2027, 1, 1))
        db.record([message(1, "rotina", "normal", "ignorar"), message(2, "rollbar:3029", "novo", "incidente")])
        db.save()
        four = Diary(self.path, date(2027, 1, 5))
        four.clean()
        self.assertEqual(len(four.rows), 2)
        four.save()
        five = Diary(self.path, date(2027, 1, 6))
        five.clean()
        self.assertEqual([r[2] for r in five.rows], ["rollbar:3029"])
        self.assertTrue(five.set_status("rollbar:3029", "novo", "encaminhado"))
        self.assertEqual(five.rows[0][0], "2027-01-01")
        self.assertTrue(five.set_status("rollbar:3029", "novo", "fechado"))
        five.save()
        next_week = Diary(self.path, date(2027, 1, 11))
        next_week.clean()
        self.assertEqual(next_week.rows, [])

    def test_invalid_record_cannot_leak_mail_data_into_diary(self):
        db = Diary(self.path, date(2027, 1, 1))
        with self.assertRaises(ValueError):
            db.record([message(1, "not-a-key|mail-body", "novo", "incidente")])
        self.assertFalse(self.path.exists())
