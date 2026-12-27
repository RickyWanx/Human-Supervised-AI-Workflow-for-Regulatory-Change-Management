# Retrieval integration contract

**Proposed for Daniel and Ricky** · The [Python protocol and exact lookup](../src/retrieval/sources.py) support a reviewed collection. Public PDF mappings and provider selection remain open. Keep the default synthetic provider usable without a model or database.

## Three capabilities, one boundary

```python
def search_corpus(self, query: str, limit: int) -> list[Source]: ...
def search_documents(self, query: str, documents: set[str], limit: int) -> list[Source]: ...
def fetch_provision(self, document: str, edition: str, provision: str) -> Source: ...
```

- **Corpus** · After G1, rank candidate passages in a fixed, eligible corpus using the approved direction. Map hits to verified provisions, deduplicate by provision and return at most `limit` complete records in relevance order. Preserve the mapping from raw hits to these records for audit. The existing graph resolves even discovery hits, so a raw excerpt cannot enter this interface.
- **Scoped** · Apply the exact allowlist of document-edition keys **before** ranking and limiting. Empty scope returns `[]`. Do not form a cross product of document names and versions. For instance, permitting A@1 and B@2 must never admit A@2. The graph requests amendment editions at G3 and supplies reference context separately from the G2 snapshot. An adapter can also serve a separate reference-only query if later needed.
- **Exact** · Require one verified record matching the full triple. Return its complete original, never the closest hit or a model reconstruction. Raise `ValueError` for unknown, ambiguous, inconsistent or unverified keys. Use `RuntimeError` or `OSError` for unavailable providers. Do not send raw provider errors or source text to logs.

Query is a nonblank approved direction, up to 3,000 characters. Accept limits of 1–12. Reject queries beyond the embedding model's token limit **including** its query prefix and special tokens. Do not silently truncate. Search may return fewer records or no matches. The graph blocks on an empty result or source mismatch. Reopen G2 to change scope. Approved documents are case decisions and must never become global index labels.

## Data and example

The strict [Source schema](../src/workflows/state.py) accepts exactly these fields. An example from the synthetic registry follows.

```json
{
  "document": "INC@1",
  "edition": "1",
  "title": "Incident reporting",
  "provision": "INC@1:2.1",
  "section": "2.1",
  "page": 3,
  "source": "synthetic://INC/1",
  "text": "Institutions must report material incidents within 72 hours of discovery."
}
```

`document`, `edition` and `provision` are 1–100 character keys using letters A–Z or a–z, digits and `@ . : _ -`. Other strings are nonblank, at most 3,000 characters. Page is a positive one-based integer. Use a stable public locator, consistent title and edition per document key. Preserve source text verbatim. Withhold overlong provisions pending a contract change. A `Source` object alone cannot prove authenticity.

```python
from src.retrieval.sources import SyntheticSources
from src.workflows.graph import Workflow

provider = SyntheticSources()
direction = "Report material incidents within 24 hours of discovery."
candidates = provider.search_corpus(direction, 5)
approved = {"INC@1"}  # supplied by G2 in a real case
hits = provider.search_documents(direction, approved, 2)
original = provider.fetch_provision("INC@1", "1", "INC@1:2.1")
assert original in hits and original in candidates
workflow = Workflow(sources=provider)
```

G2 may classify `OPS@1` as reference and `REC@1` as excluded. Only `INC@1` may supply targets in this example. G3 cannot introduce unseen passages under the current contract. Its amendment hits must match the approved snapshot field for field. On a larger corpus, a scoped search may surface new passages. That blocks the plan. For the pilot, curate a small set that fits 12 passages and test this case. Expanding the snapshot with a separate evidence review needs team agreement. Repeating the same search cannot resolve it.

## Connecting an index to the workflow

The optional `ReviewedSources` adapter supplies the exact lookup for a small collection. Supply two things.

1. A list of `Source` originals independently checked against a frozen, eligible set of editions. Keep a separate verification record and file digest for each edition. Do not populate the list from raw hits.
2. A search function with the following signature.

```python
def rank(query: str, documents: set[str], limit: int) -> list[tuple[str, str, str]]:
    ...
```

For `rank("Report material incidents within 24 hours of discovery.", {"INC@1"}, 2)` a valid result is `[("INC@1", "1", "INC@1:2.1"), ("INC@1", "1", "INC@1:2.2")]`. Each tuple contains the document key, edition and provision key in that order. Return up to `limit` distinct triples. An overlapping chunk can contribute to the same match, with provenance retained on the search side. Resolve the mapping using the checked edition and source span. A section heading alone is insufficient. Raise `ValueError` if the mapping cannot be verified or the index no longer matches the frozen files.

```python
from src.retrieval.sources import ReviewedSources
from src.workflows.graph import Workflow

# checked_originals and rank are supplied by the corpus and search owners.
workflow = Workflow(sources=ReviewedSources(checked_originals, rank))
```

The adapter passes the full eligible document set at discovery and the approved amendment subset during planning. It returns no hits for empty scope, rechecks the returned identities, collapses repeated keys in first-hit order and supplies original text from the registered records. A mismatched edition or unknown key fails the batch. It cannot check how the search provider ranked its inputs, whether a valid key was mapped to the right chunk or whether the human-checked list is correct. The default application still uses the synthetic provider.

## Provider-side records to add

| Layer | Durable information | Use |
| --- | --- | --- |
| Document | Stable family key such as INC, title, issuer, authoritative public locator | Relate editions without collapsing them. |
| Edition | Unique document key, edition label, effective date or explicit unknown, source file digest, verification status and provenance | Freeze eligible pre-change sources. Keep the published answer out of the index. |
| Provision | Globally unique ID within the registry, parent edition, section path, order, page range and offsets, checked text, verification record | Resolve exact wording and distinguish repeated numbering in annexes. |
| Chunk | Stable ID derived from edition, extraction version and span, start/end pages and offsets, linked provision IDs, parser and embedding configuration | Explain which overlapping spans produced each hit. Many chunks may point to one provision and one chunk may straddle several. |
| Search record | Corpus snapshot, allowed keys, rank, raw score where available, chunk IDs, matched provision IDs and rejection reasons | Reproduce scoring and report unresolved candidates. Keep separately from strict Source fields. |

A small checked JSON registry is sufficient initially. Compare extracted text against the original page, including wrapped paragraphs, tables, exceptions and footnotes. Retain the extraction method and who verified it. Withhold uncertain mappings and report the coverage gap. For a known required target, block rather than omit it. The current service cannot display partial-resolution warnings, so fail the batch if skipping a hit would conceal missing evidence. Keep unresolved hits in a separate discovery diagnostic. Later, agree how to carry richer provenance into the case history.

## Assessment of the two prototypes

| Area | main at ee9b767 | Daniel at 161f8b8 |
| --- | --- | --- |
| PDF and chunking | pypdf text pages, heuristic section detection, page fallback | PyMuPDF spans and layout, repeating-text suppression, heading heuristics and fallback. Check for lost repeated obligations. |
| Embedding and storage | ONNX MiniLM, local Chroma, integrity and completion checks | Sentence Transformers mxbai-embed-large-v1 with query prefix, local Qdrant cosine and completion marker |
| Metadata | Relative source, page range, section status, optional PDF title/version | Also version/date clues from PDF metadata, first-page banner or filename, and similarity score. Guesses require verification. |
| Selection | Corpus search. `search_index` labels results `exact=False`. | `retrieve(index_path, question, limit, *, source=None, version=None, min_score=None)` can prefilter one source/version pair. No multi-edition allowlist or exact resolver. |
| Stable identity | Sequential index IDs | Random point UUIDs. Neither implementation returns durable provision-to-chunk links. |

Both use 200-token chunks with 30-token overlap. Neither proves that an inferred heading is a provision. Daniel's score is clamped to [0, 1]. It cannot serve as a calibrated ambiguity threshold. The two branches change the parser, model and store together, so a difference in retrieval accuracy cannot be attributed to the database alone.

**Recommendation** · Pilot Daniel's local Qdrant adapter for its existing source and version filtering. For a few editions, query each approved pair and merge ranks deterministically by score and stable key, or use a single filter on immutable edition keys. Verify returned keys again. Chroma remains viable for a smaller dependency footprint with the existing MiniLM pipeline. Its retrieval wrapper would need scope filters. Compare coverage, latency and memory on the same corpus with the same embeddings before selecting a store. Neither choice supplies authoritative wording. No migration or provider selection is implied.

## Handoff and acceptance

1. **Daniel and Ricky** agree on two small editions, a reference, an excluded document, an overlapping passage and an unresolved heading. Check the provision registry against the originals with a second reader.
2. **Daniel** confirms the stable chunk identifiers and source/version fields, then connects scoped ranking to the checked provision keys. Test overlaps, unknown mappings, incomplete builds and the prefixed query length.
3. **Ricky** supplies the reviewed lookup and tests the workflow against the shared fixture. Preserve case isolation, approval boundaries and history. Jasmine checks citation use. Frankie exposes location and unresolved-source failures.
4. **Team** runs `python -m unittest src.evaluations.test_sources src.evaluations.test_workflow` and repeats the contract against the adapter fixture. Verify wrong editions, cross-pair leaks, empty scope, duplicate hits, reference promotion only after G2, drift between searches and failure before drafting on missing originals. Confirm identical originals persist through approval and export.
5. Before integration, demonstrate one public case with the later published answer held back, report missing mappings and record a clean restart. Keep offline demonstrations independent. The current tests exercise the fixture and graph, without certifying any live embedding or PDF adapter.
