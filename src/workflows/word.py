"""Word extracts from a single checked proposal. The source document is never modified."""

import re
from datetime import datetime
from difflib import SequenceMatcher
from io import BytesIO

from docx import Document
from docx.shared import Mm, Pt, RGBColor

from src.workflows.review import export_approved


def _redline(paragraph, original, proposed):
    # Keep spaces, punctuation and line breaks so either reading can be reconstructed.
    before, after = (re.findall(r"\s+|\w+|[^\w\s]", text) for text in (original, proposed))
    for operation, i, j, k, end in SequenceMatcher(None, before, after, autojunk=False).get_opcodes():
        if operation == "equal":
            paragraph.add_run("".join(before[i:j]))
        if operation in ("delete", "replace"):
            deleted = paragraph.add_run("".join(before[i:j]))
            deleted.font.strike = True
            deleted.font.color.rgb = RGBColor.from_string("9B2832")
        if operation in ("insert", "replace"):
            inserted = paragraph.add_run("".join(after[k:end]))
            inserted.underline = True
            inserted.font.color.rgb = RGBColor.from_string("075D84")


def _render(proposal, *, redline):
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Mm(210), Mm(297)
    section.left_margin = section.right_margin = Mm(23)
    normal = doc.styles["Normal"].font
    normal.name, normal.size = "Calibri", Pt(12)
    doc.styles["Caption"].font.size = Pt(10)
    draft = proposal["draft"]
    label = "Visual redline" if redline else "Clean wording"
    doc.core_properties.title = f"Proposed amendments · {label}"
    doc.core_properties.author = "Regulatory Change Management Project Team"
    doc.core_properties.comments = ""
    doc.core_properties.created = doc.core_properties.modified = datetime.fromisoformat(proposal["updated"])
    section.header.paragraphs[0].text = f"AMENDMENT PROPOSAL     /     {label.upper()}"
    section.footer.paragraphs[0].text = f"Case {proposal['case_id']}    /    Draft version {draft['version']}"
    doc.add_heading("Proposed amendments", 0)
    doc.add_paragraph("Affected provisions only. This extract does not replace the source document.")
    if redline:
        legend = doc.add_paragraph(style="Caption")
        legend.add_run("Deletions").font.strike = True
        legend.add_run(" and ")
        legend.add_run("additions").underline = True
        legend.add_run(" are visual annotations. Word Track Changes is off.")

    plan = proposal["approvals"]["G3"]["value"]
    changes = {item["provision"]: item["wording"] for item in draft["changes"]}
    for entry in plan["entries"]:
        key = entry["provision"]
        source = plan["sources"][key]
        doc.add_heading(f"{source['title']} · {source['section']}", 1)
        locator = doc.add_paragraph(style="Caption")
        locator.paragraph_format.keep_with_next = True
        locator.add_run(f"{source['document']} · Edition {source['edition']} · {key} · p. {source['page']}\n"
                        f"{source['source']}")
        body = doc.add_paragraph()
        body.paragraph_format.widow_control = True
        # Word represents a logical line break with one element, even for Windows CRLF.
        wording = changes[key].replace("\r\n", "\n")
        if redline:
            _redline(body, source["text"].replace("\r\n", "\n"), wording)
        else:
            body.add_run(wording)
    buffer = BytesIO()
    doc.save(buffer)
    return buffer.getvalue()


def approved_documents(state) -> tuple[bytes, bytes]:
    """Return clean and visual redline DOCX bytes for the same final draft."""
    proposal = export_approved(state)
    try:
        return _render(proposal, redline=False), _render(proposal, redline=True)
    except ValueError as exc:
        # Do not strip unsupported XML characters from approved text.
        raise ValueError("Word cannot represent this content. Use the approved JSON record.") from exc
