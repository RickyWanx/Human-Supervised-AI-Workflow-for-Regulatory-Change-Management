"""Reviewed provision lookup, synthetic fixtures and discovery-only excerpt search."""

from collections.abc import Callable, Iterable
from typing import Protocol

from src.workflows.state import Source


class Sources(Protocol):
    def search_corpus(self, query: str, limit: int) -> list[Source]: ...
    def search_documents(self, query: str, documents: set[str], limit: int) -> list[Source]: ...
    def fetch_provision(self, document: str, edition: str, provision: str) -> Source: ...


ProvisionKey = tuple[str, str, str]  # document key, edition, provision key
Rank = Callable[[str, set[str], int], list[ProvisionKey]]


class ReviewedSources:
    """Resolve ranked keys against a small, independently checked edition snapshot.

    The caller verifies originals before registration. Search cannot supply wording.
    """

    def __init__(self, originals: Iterable[Source], rank: Rank):
        self._rank = rank
        self._originals = {}
        self._editions = {}
        for record in originals:
            source = Source.model_validate(record)
            identity = (source.edition, source.title, source.source)
            if self._editions.setdefault(source.document, identity) != identity:
                raise ValueError("One document key must identify a single edition.")
            if source.provision in self._originals:
                raise ValueError("Duplicate provision key in the reviewed snapshot.")
            self._originals[source.provision] = source

    def fetch_provision(self, document: str, edition: str, provision: str) -> Source:
        source = self._originals.get(provision)
        if source is None or (source.document, source.edition) != (document, edition):
            raise ValueError("No reviewed original for this provision and edition.")
        return source.model_copy()

    def search_corpus(self, query: str, limit: int = 12) -> list[Source]:
        return self.search_documents(query, set(self._editions), limit)

    def search_documents(self, query: str, documents: set[str], limit: int = 12) -> list[Source]:
        if (not isinstance(query, str) or not query.strip() or len(query) > 3000
                or type(limit) is not int or not 1 <= limit <= 12):
            raise ValueError("Check the direction and retrieval limit.")
        if not isinstance(documents, set):
            raise ValueError("Provide a set of document keys.")
        if not documents:
            return []
        if not documents <= self._editions.keys():
            raise ValueError("The requested edition is outside the reviewed snapshot.")
        keys = self._rank(query, documents.copy(), limit)
        if not isinstance(keys, list) or len(keys) > limit:
            raise ValueError("Invalid number of ranked provisions.")
        hits = {}
        for key in keys:
            if not isinstance(key, tuple) or len(key) != 3 or not all(isinstance(v, str) for v in key):
                raise ValueError("Expected a document, edition and provision key.")
            if key[0] not in documents:
                raise ValueError("Search returned an out-of-scope edition.")
            original = self.fetch_provision(*key)
            hits[original.provision] = original
        return list(hits.values())


def _sample(code, title, section, page, text):
    return Source(document=f"{code}@1", edition="1", title=title, section=section, page=page,
                  source=f"synthetic://{code}/1", provision=f"{code}@1:{section}", text=text)


SAMPLES = (
    _sample("INC", "Incident reporting", "2.1", 3,
            "Institutions must report material incidents within 72 hours of discovery."),
    _sample("INC", "Incident reporting", "2.2", 3,
            "The initial report must include the date of discovery and the affected services."),
    _sample("OPS", "Operational response", "4.1", 6,
            "The response team must escalate a material incident to compliance within 48 hours of discovery."),
    _sample("DEF", "Reporting definitions", "1.3", 2,
            "A material incident is an event that substantially disrupts a core service."),
    _sample("REC", "Record retention", "3.1", 5,
            "Institutions must retain incident records for three years."),
)


class SyntheticSources:
    """Only the synthetic catalog has verified editions and exact text in this demo."""

    @staticmethod
    def _rank(query, limit, candidates):
        if not query.strip() or not 1 <= limit <= 12:
            raise ValueError("Provide a direction and a limit between 1 and 12.")
        terms = set(query.lower().split())
        ranked = sorted(candidates, key=lambda item: -len(terms & set(item.text.lower().split())))
        return [item.model_copy() for item in ranked[:limit]]

    def search_corpus(self, query, limit=12):
        return self._rank(query, limit, SAMPLES)

    def search_documents(self, query, documents, limit=12):
        return self._rank(query, limit, (item for item in SAMPLES if item.document in documents))

    def fetch_provision(self, document, edition, provision):
        for item in SAMPLES:
            if (item.document, item.edition, item.provision) == (document, edition, provision):
                return item.model_copy()
        raise ValueError("Unknown provision or edition. Check the approved source.")


def search_index(index_path, query, limit=5):
    """Discovery only. Never promote inferred PDF headings or chunks to original provisions."""
    from src.retrieval.index import retrieve

    if not 1 <= limit <= 12:
        raise ValueError("Choose a retrieval limit between 1 and 12.")
    return [{"source": hit["source"], "page": hit["page"], "end_page": hit.get("end_page", hit["page"]),
             "excerpt": hit["text"], "section": hit.get("section"),
             "version": hit.get("document_version"), "version_status": hit.get("version_status", "unknown"),
             "exact": False} for hit in retrieve(index_path, query, limit)]
