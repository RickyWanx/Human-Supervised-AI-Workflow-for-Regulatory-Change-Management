"""Verify the approved extraction boundary and both readings of the Word redline."""

import json
import unittest
from io import BytesIO

from docx import Document

from src.evaluations.test_workflow import INTENT, TARGET, proposed, ticket
from src.workflows.graph import Workflow
from src.workflows.word import approved_documents


def bodies(doc):
    return [p for p in doc.paragraphs if p.style.name == "Normal"][1:]


class WordTests(unittest.TestCase):
    def setUp(self):
        self.service = Workflow()
        self.case = self.service.create_case(intent=INTENT)

    def act(self, action="approve", payload=None):
        self.case = self.service.submit_review(**ticket(self.case), action=action,
                                               payload=proposed(self.case) if payload is None else payload)

    def test_only_approved_version_can_be_exported(self):
        for gate in ("G1", "G2", "G3", "G4"):
            self.assertEqual(self.case["gate"], gate)
            with self.assertRaises(ValueError):
                approved_documents(self.case)
            self.act()
        self.case["draft"]["changes"][0]["wording"] += "\n"
        with self.assertRaises(ValueError):
            approved_documents(self.case)

    def test_clean_and_redline_follow_one_plan_and_reproduce_both_texts(self):
        self.act()
        self.act("revise", {"feedback": "Amend OPS"})
        self.act()
        entries = list(reversed(proposed(self.case)["entries"]))
        self.act(payload={"entries": entries})
        replacement = "Institutions shall notify the regulator within 24 hours.\n保留 records & evidence <A>."
        self.act("edit", {"wording": {TARGET: replacement}})
        self.act()
        approved = self.service.export_case(self.case["case_id"])
        clean, redline = (Document(BytesIO(blob)) for blob in approved_documents(self.case))
        plan = approved["approvals"]["G3"]["value"]
        changes = {row["provision"]: row["wording"] for row in approved["draft"]["changes"]}
        self.assertEqual(len(bodies(clean)), 2)
        self.assertEqual(len(bodies(redline)), 2)
        for doc in (clean, redline):
            footer = doc.sections[0].footer.paragraphs[0].text
            self.assertIn(approved["case_id"], footer)
            self.assertIn(f"Draft version {approved['draft']['version']}", footer)
            text = "\n".join(p.text for p in doc.paragraphs)
            self.assertIn("Affected provisions only", text)
            self.assertNotIn("DEF@1", text)
            self.assertNotIn("REC@1", text)
            self.assertNotIn("INC@1:2.2", text)
            self.assertLess(text.index(entries[0]["provision"]), text.index(entries[1]["provision"]))
            for entry in entries:
                source = plan["sources"][entry["provision"]]
                for label in (source["title"], source["source"], source["provision"], "Edition 1"):
                    self.assertIn(label, text)
        for entry, clean_text, marked in zip(entries, bodies(clean), bodies(redline), strict=True):
            key = entry["provision"]
            old = "".join(r.text for r in marked.runs if not r.underline)
            new = "".join(r.text for r in marked.runs if not r.font.strike)
            self.assertEqual(old, plan["sources"][key]["text"])
            self.assertEqual(new, changes[key])
            self.assertEqual(clean_text.text, new)
            self.assertTrue(any(r.underline for r in marked.runs))
            self.assertTrue(any(r.font.strike for r in marked.runs))
        self.assertEqual(approved, self.service.export_case(self.case["case_id"]))

    def test_missing_original_fails_closed(self):
        for _ in range(4):
            self.act()
        del self.case["approvals"]["G3"]["value"]["sources"][TARGET]
        with self.assertRaises(ValueError):
            approved_documents(self.case)

    def test_unrepresentable_text_keeps_json_available(self):
        for _ in range(3):
            self.act()
        self.act("edit", {"wording": {TARGET: "Keep the approved wording.\x01"}})
        self.act()
        with self.assertRaisesRegex(ValueError, "Word cannot represent"):
            approved_documents(self.case)
        self.assertIn(r"\u0001", json.dumps(self.service.export_case(self.case["case_id"])))

    def test_windows_line_break_is_one_word_break(self):
        for _ in range(3):
            self.act()
        wording = "First line.\r\nNext line."
        self.act("edit", {"wording": {TARGET: wording}})
        self.act()
        for blob in approved_documents(self.case):
            paragraph = bodies(Document(BytesIO(blob)))[0]
            self.assertEqual("".join(r.text for r in paragraph.runs if not r.font.strike),
                             "First line.\nNext line.")
        self.assertEqual(self.case["draft"]["changes"][0]["wording"], wording)
