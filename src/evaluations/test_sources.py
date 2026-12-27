"""Offline contract checks for the reviewed synthetic source fixture."""

import unittest
from unittest.mock import Mock, patch

from src.retrieval.sources import SAMPLES, ReviewedSources, SyntheticSources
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


class ReviewedSourceTests(unittest.TestCase):
    def setUp(self):
        self.first = SAMPLES[0].model_copy()
        self.second = self.first.model_copy(update={
            "document": "INC@2", "edition": "2", "provision": "INC@2:2.1",
            "text": "Second edition.", "source": "synthetic://INC/2",
        })
        self.keys = [(s.document, s.edition, s.provision) for s in (self.first, self.second)]
        self.rank = Mock(return_value=self.keys)
        self.sources = ReviewedSources([self.first, self.second], self.rank)

    def test_originals_are_isolated_from_caller_and_search(self):
        self.first.text = "Later edit."
        self.assertEqual(self.sources.fetch_provision(*self.keys[0]), SAMPLES[0])
        self.rank.assert_not_called()
        hits = self.sources.search_corpus("incident", 2)
        self.rank.assert_called_once_with("incident", {"INC@1", "INC@2"}, 2)
        self.assertEqual(hits, [SAMPLES[0], self.second])
        hits[1].text = "Returned copy."
        self.assertEqual(self.sources.fetch_provision(*self.keys[1]), self.second)

    def test_conflicting_records_are_rejected_at_registration(self):
        for record in (self.first, self.second.model_copy(update={"document": "INC@1"})):
            with self.assertRaises(ValueError):
                ReviewedSources([self.first, record], self.rank)

    def test_scope_is_passed_before_ranking_and_rechecked_on_return(self):
        self.assertEqual(self.sources.search_documents("incident", set()), [])
        with self.assertRaises(ValueError):
            self.sources.search_documents("incident", {"INC@3"})
        self.rank.assert_not_called()

        def bad_rank(query, documents, limit):
            self.assertEqual(documents, {"INC@1"})
            documents.add("INC@2")
            return self.keys

        self.rank.side_effect = bad_rank
        with self.assertRaisesRegex(ValueError, "out-of-scope"):
            self.sources.search_documents("incident", {"INC@1"}, 2)

    def test_one_bad_key_blocks_the_batch(self):
        for key in (("INC@1", "2", "INC@2:2.1"), ("INC@1", "1", "unknown"),
                    ("INC@1", "2", "INC@1:2.1"), {"text": "Excerpt"}, ("INC@1",)):
            self.rank.return_value = [self.keys[0], key]
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.sources.search_corpus("incident", 2)

    def test_overlapping_hits_keep_first_rank_and_respect_limit(self):
        self.rank.return_value = [self.keys[1], self.keys[0], self.keys[1]]
        self.assertEqual(self.sources.search_corpus("incident", 3), [self.second, self.first])
        with self.assertRaises(ValueError):
            self.sources.search_corpus("incident", 2)

    def test_invalid_queries_do_not_reach_the_ranker(self):
        for query, scope, limit in (("", {"INC@1"}, 1), ("a" * 3001, {"INC@1"}, 1),
                                    ("report", None, 1), ("report", {"INC@1"}, True),
                                    ("report", {"INC@1"}, 13)):
            with self.assertRaises(ValueError):
                self.sources.search_documents(query, scope, limit)
        self.rank.assert_not_called()
