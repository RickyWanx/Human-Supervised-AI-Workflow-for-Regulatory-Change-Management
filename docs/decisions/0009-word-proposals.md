# 0009 — Word proposals at the approved draft boundary

**Status** · Implemented for the local POC. Native revisions and reimport deferred.

Keep the web application responsible for evidence, decisions and review history. Generate a clean extract and a visual redline in memory from the same approved version, retaining the JSON record. Use the exact G3 originals, G3 order, source, edition, section and page. A replacement may appear only once per approved target. Never infer omitted provisions or modify an original.

A full replacement document would require a verified source template, stable anchors for every affected provision and a way to check untouched content. These are unavailable. A visual comparison using strikeout and underline works on verified text alone. It cannot support accepting or rejecting individual revisions in Word. JSON retains the authoritative case record, including the original line endings.

Native Track Changes would require correct revision ownership, identifiers and paragraph boundaries as well as testing accept/reject behaviour across Word versions, lists and tables. Generating XML tags alone would not establish reliability. Defer until representative source DOCX files and Word compatibility tests are available.

For large reviews, consider an editable Word copy carrying case, version and provision identifiers. Reconcile human edits against the exported version. Reject stale or conflicting imports, show the differences in the web application, reopen scope for new targets and always require new validation and G4 approval. Preserve original formatting where a verified DOCX template exists. A downloaded file currently has no authority to change a case.
