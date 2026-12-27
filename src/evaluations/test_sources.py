"""Offline contract checks for the reviewed synthetic source fixture."""

import unittest
from unittest.mock import patch

from src.retrieval.sources import SAMPLES, SyntheticSources
from src.workflows.state import Source


class SourceTests(unittest.TestCase):
    def setUp(self):
        self.sources = SyntheticSources()

    def test_search_results_are_unique_resolvable_copies(self):
        hits = self.sources.search_corpus("incident reporting", 5)
        self.assertEqual(len({hit.provision for hit in hits}), 5)
        for hit in hits:
            original = self.sources.fetch_provision(hit.document, hit.edition, hit.provision)
            self.assertEqual(original, hit)
            hit.text = "Changed outside the registry."
            self.assertEqual(original, self.sources.fetch_provision(hit.document, hit.edition, hit.provision))

    def test_scope_precedes_limit_and_never_expands_empty_set(self):
        unrelated = [SAMPLES[0].model_copy(update={"provision": f"INC@1:{n}"}) for n in range(12)]
        with patch("src.retrieval.sources.SAMPLES", [*unrelated, SAMPLES[-1]]):
            self.assertEqual(self.sources.search_documents("report", {"REC@1"}, 1), [SAMPLES[-1]])
            self.assertEqual(self.sources.search_documents("report", set(), 1), [])
            self.assertEqual(self.sources.search_documents("report", {"REC@2"}, 1), [])

    def test_exact_lookup_rejects_mismatched_keys(self):
        for keys in (("INC@1", "2", "INC@1:2.1"), ("OPS@1", "1", "INC@1:2.1"),
                     ("INC@1", "1", "INC@1:2.9")):
            with self.assertRaises(ValueError):
                self.sources.fetch_provision(*keys)

    def test_excerpt_cannot_be_silently_substituted_or_trimmed(self):
        record = SAMPLES[0].model_dump()
        text = "  Original wording.\n"
        self.assertEqual(Source.model_validate({**record, "text": text}).text, text)
        for edit in ({"text": " "}, {"exact": False}, {"page": 0}, {"edition": ""}, {"text": "a" * 3001}):
            with self.assertRaises(ValueError):
                Source.model_validate({**record, **edit})

    def test_search_bounds(self):
        for query, limit in ((" ", 5), ("report", 0), ("report", 13)):
            with self.assertRaises(ValueError):
                self.sources.search_corpus(query, limit)
