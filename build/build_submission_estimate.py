#!/usr/bin/env python3
"""Measure how long the thesis actually is under submission conditions.

Double-spaced 12pt Times, review appendices stripped, every table and figure
pulled out of the prose and collected at the back. Pages lays it out and the
page numbers are read back from its own PDF, so this is a measurement rather
than a words-per-page estimate.

    python3 build_submission_estimate.py
"""

import os
import re
import shutil
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(HERE, "..", "docs")
STEM = "Thesis_SubmissionEstimate"
MD = os.path.join(HERE, STEM + ".md")
DOCX = os.path.join(HERE, STEM + ".docx")
PDF = os.path.join(HERE, STEM + ".pdf")
REF = os.path.join(HERE, STEM + "_reference.docx")

CHAPTERS = [
    ("Chapter 1 — Introduction and research question",
     "Thesis_Ch1_Introduction_canonical_20261217.md"),
    ("Chapter 2 — Hypotheses",
     "Thesis_Ch2_Hypotheses_canonical_20261215.md"),
    ("Chapter 3 — Literature review",
     "Thesis_Ch3_LitReview_canonical_20261213.md"),
    ("Chapter 4 — Data collection and methodology",
     "Thesis_Ch4_Methodology_canonical_20261215.md"),
    ("Chapters 5 and 6 — Analysis and Results",
     "Thesis_Ch5-6_Analysis_Results_canonical_20261217.md"),
    ("Chapter 7 — Discussion",
     "Thesis_Ch7_Discussion_canonical_20261215.md"),
    ("Chapter 8 — Conclusion",
     "Thesis_Ch8_Conclusion_canonical_20261221.md"),
    ("References",
     "Thesis_References_canonical_20261221.md"),
    ("Appendix A — Power and the design effect",
     "Thesis_S3-7_Power_canonical_20261205.md"),
    ("Appendix B1 — Pre-registration",
     "Thesis_S3-8_PreRegistration_canonical_20261205.md"),
    ("Appendix B2 — Deviations log",
     "Thesis_AppendixB_Deviations_canonical_20261215.md"),
    ("Appendix C — Supplementary results",
     "Thesis_AppendixC_Supplementary_canonical_20261220.md"),
    ("Appendix D — Supplementary analyses",
     "Thesis_AppendixD_Supplementary_canonical_20261220.md"),
    ("Appendix E — Acronyms and terms",
     "Thesis_AppendixE_AcronymKey_canonical_20261221.md"),
]


def make_reference():
    """A pandoc reference document: double-spaced 12pt Helvetica, all black."""
    base = os.path.join(HERE, "_pandoc_default.docx")
    with open(base, "wb") as f:
        f.write(subprocess.run(
            ["pandoc", "--print-default-data-file", "reference.docx"],
            check=True, capture_output=True).stdout)

    spacing = ('<w:spacing w:line="480" w:lineRule="auto" '
               'w:before="0" w:after="0"/>')
    fonts = ('<w:rFonts w:ascii="Helvetica" w:hAnsi="Helvetica" '
             'w:cs="Helvetica"/><w:sz w:val="24"/>'
             '<w:szCs w:val="24"/><w:color w:val="000000"/>')
    # Headings keep their own sizes and spacing but take the same face, so the
    # document has one font throughout.
    heading_font = ('<w:rFonts w:ascii="Helvetica" w:hAnsi="Helvetica" '
                    'w:cs="Helvetica"/>')

    src = zipfile.ZipFile(base)
    with zipfile.ZipFile(REF, "w", zipfile.ZIP_DEFLATED) as out:
        for item in src.infolist():
            data = src.read(item.filename)
            if item.filename == "word/styles.xml":
                x = data.decode("utf-8")
                # Only the body text styles move; headings keep their own
                # spacing so the measurement is not flattered by tight titles.
                for sid in ("Normal", "BodyText", "FirstParagraph",
                            "Compact", "SourceCode"):
                    x = re.sub(
                        rf'(<w:style [^>]*w:styleId="{sid}"[^>]*>.*?<w:pPr>)',
                        r"\1" + spacing, x, flags=re.S)
                    x = re.sub(
                        rf'(<w:style [^>]*w:styleId="{sid}"[^>]*>.*?<w:rPr>)',
                        r"\1" + fonts, x, flags=re.S)
                for sid in ("Heading1", "Heading2", "Heading3", "Heading4",
                            "Heading5", "Heading6", "Title", "Subtitle",
                            "TableCaption", "ImageCaption", "Caption"):
                    x = re.sub(
                        rf'(<w:style [^>]*w:styleId="{sid}"[^>]*>.*?<w:rPr>)',
                        r"\1" + heading_font, x, flags=re.S)
                # Every colour in the stylesheet goes black. Pandoc's default
                # headings are blue and the hyperlink style is too.
                x = re.sub(r'<w:color w:val="(?!000000)[0-9A-Fa-f]{6}"',
                           '<w:color w:val="000000"', x)
                data = x.encode("utf-8")
            out.writestr(item, data)
    src.close()
    os.remove(base)


FOOTER = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
    '<w:p><w:pPr><w:jc w:val="center"/>'
    '<w:spacing w:line="240" w:lineRule="auto" w:before="0" w:after="0"/>'
    '</w:pPr>'
    '<w:r><w:rPr><w:rFonts w:ascii="Helvetica" w:hAnsi="Helvetica"/>'
    '<w:sz w:val="20"/><w:color w:val="000000"/></w:rPr>'
    '<w:fldChar w:fldCharType="begin"/></w:r>'
    '<w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
    '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
    '<w:r><w:t>1</w:t></w:r>'
    '<w:r><w:fldChar w:fldCharType="end"/></w:r>'
    '</w:p></w:ftr>'
)


def add_page_numbers(docx):
    """Put a centred page number in the footer of the built document.

    Written into the output rather than the reference document, because
    pandoc does not carry a footer across from a reference file.
    """
    rel_id = "rIdFooterPage"
    src = zipfile.ZipFile(docx)
    items = [(i.filename, src.read(i.filename)) for i in src.infolist()]
    src.close()

    with zipfile.ZipFile(docx, "w", zipfile.ZIP_DEFLATED) as out:
        for name, data in items:
            if name == "[Content_Types].xml":
                x = data.decode("utf-8").replace(
                    "</Types>",
                    '<Override PartName="/word/footer1.xml" ContentType='
                    '"application/vnd.openxmlformats-officedocument.'
                    'wordprocessingml.footer+xml"/></Types>')
                data = x.encode("utf-8")
            elif name == "word/_rels/document.xml.rels":
                x = data.decode("utf-8").replace(
                    "</Relationships>",
                    f'<Relationship Id="{rel_id}" Type="http://schemas.'
                    'openxmlformats.org/officeDocument/2006/relationships/'
                    'footer" Target="footer1.xml"/></Relationships>')
                data = x.encode("utf-8")
            elif name == "word/document.xml":
                x = data.decode("utf-8")
                ref = f'<w:footerReference w:type="default" r:id="{rel_id}"/>'
                if "<w:sectPr" in x:
                    x = re.sub(r"(<w:sectPr[^>]*>)", r"\1" + ref, x, count=1)
                data = x.encode("utf-8")
            out.writestr(name, data)
        out.writestr("word/footer1.xml", FOOTER)


def move_toc_after_cover(docx):
    """Put the contents page after the cover, not before it.

    Pandoc writes the table of contents as the first thing in the body, which
    lands it on top of the cover page. It belongs after the cover and before
    Chapter 1, so it moves to just ahead of the first heading.
    """
    src = zipfile.ZipFile(docx)
    items = [(i.filename, src.read(i.filename)) for i in src.infolist()]
    src.close()
    with zipfile.ZipFile(docx, "w", zipfile.ZIP_DEFLATED) as out:
        for name, data in items:
            if name == "word/document.xml":
                x = data.decode("utf-8")
                m = re.search(r"<w:sdt>.*?</w:sdt>", x, re.S)
                first_heading = re.search(
                    r'<w:p>(?:(?!</w:p>).)*?<w:pStyle w:val="Heading1"', x, re.S)
                if m and first_heading:
                    toc = m.group(0)
                    x = x.replace(toc, "", 1)
                    at = re.search(
                        r'<w:p>(?:(?!</w:p>).)*?<w:pStyle w:val="Heading1"',
                        x, re.S).start()
                    x = x[:at] + toc + x[at:]
                data = x.encode("utf-8")
            out.writestr(name, data)


def single_space_tables(docx):
    """Set every paragraph inside a table to single spacing.

    Table cells carry BodyText, which is the body style and has to stay
    double-spaced, so this cannot be done through the stylesheet. Walking the
    generated file and overriding spacing paragraph by paragraph inside
    <w:tbl> is the reliable way. Prose is untouched.
    """
    single = '<w:spacing w:line="240" w:lineRule="auto" w:before="0" w:after="0"/>'

    def fix_table(m):
        tbl = m.group(0)
        tbl = re.sub(r"<w:pPr>", "<w:pPr>" + single, tbl)
        # Paragraphs with no properties block at all need one.
        tbl = re.sub(r"<w:p>(?!<w:pPr>)", "<w:p><w:pPr>" + single + "</w:pPr>",
                     tbl)
        return tbl

    src = zipfile.ZipFile(docx)
    items = [(i, src.read(i.filename)) for i in src.infolist()]
    src.close()
    with zipfile.ZipFile(docx, "w", zipfile.ZIP_DEFLATED) as out:
        for item, data in items:
            if item.filename == "word/document.xml":
                x = data.decode("utf-8")
                x = re.sub(r"<w:tbl>.*?</w:tbl>", fix_table, x, flags=re.S)
                data = x.encode("utf-8")
            out.writestr(item, data)


def strip_review_appendix(text):
    """Remove the working notes that are not part of the thesis."""
    return re.split(r"(?m)^#+ *NOT PART OF THE CHAPTER", text)[0]


def strip_draft_note(text):
    """Remove the italic editorial note under a chapter title."""
    return re.sub(r"(?ms)^\*Draft.*?\*\s*\n", "", text, count=1)


def split_exhibits(text, bucket, label):
    """Pull tables and figures out of the prose and into `bucket`.

    Returns the prose with each exhibit replaced by nothing. Captions travel
    with their exhibit.
    """
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        line = lines[i]

        # A figure: the image line, plus a bold caption paragraph after it.
        # The caption sits after a blank line, so step over that to reach it;
        # without this the caption stays in the chapter and the figure moves to
        # the back on its own.
        if line.startswith("!["):
            block = [line]
            i += 1
            while i < len(lines) and lines[i].strip():
                block.append(lines[i])
                i += 1
            j = i
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and lines[j].lstrip().startswith("**Figure"):
                block.append("")
                while j < len(lines) and lines[j].strip():
                    block.append(lines[j])
                    j += 1
                i = j
            bucket.append((label, "\n".join(block)))
            continue

        # A table: optional bold caption, then contiguous pipe rows.
        if line.startswith("|"):
            start = len(out)
            caption = []
            # Walk back over a blank line to pick up a bold caption.
            j = start - 1
            while j >= 0 and not out[j].strip():
                j -= 1
            k = j
            while k >= 0 and out[k].strip():
                k -= 1
            if j >= 0 and out[k + 1].lstrip().startswith("**Table"):
                caption = out[k + 1:j + 1]
                del out[k + 1:]
            # The blank line after the caption has to be kept. Without it
            # pandoc reads the caption, the header row and every data row as
            # one paragraph, and the table comes out as text full of pipes.
            block = list(caption) + [""] if caption else []
            while i < len(lines) and lines[i].startswith("|"):
                block.append(lines[i])
                i += 1
            bucket.append((label, "\n".join(block)))
            continue

        out.append(line)
        i += 1
    return "\n".join(out)


TITLE = "Attributing convergence in agent populations"

# The cover page carries no page number, which Pages cannot be told from here.
# Put a section break after the cover in Pages, then start the body at 1.
COVER = "\n\n".join([
    "Columbia University",
    "Master's Thesis, GR5999-03",
    TITLE,
    "Adeline Setiawan",
    "Professor: Kenneth Grossberger",
    "Advisor: Greg Eirich",
    "```{=openxml}\n<w:p><w:r><w:br w:type=\"page\"/></w:r></w:p>\n```",
])


def build():
    exhibits = []
    body = [COVER, ""]
    for title, fn in CHAPTERS:
        with open(os.path.join(DOCS, fn)) as f:
            t = strip_draft_note(strip_review_appendix(f.read()))
        t = re.sub(r"(?m)^# .*\n", f"# {title}\n", t, count=1)
        t = split_exhibits(t, exhibits, title)
        t = re.sub(r"\n{3,}", "\n\n", t)
        body.append(t)
        body.append("\n")

    body.append("\n# Tables and figures\n")
    for label, block in exhibits:
        body.append(f"*{label}*\n\n{block}\n")

    with open(MD, "w") as f:
        f.write("\n".join(body))
    subprocess.run(["pandoc", "-f", "markdown", "-t", "docx",
                    "--reference-doc", REF,
                    "--resource-path", DOCS,
                    "--toc", "--toc-depth=2",
                    "-o", DOCX, MD], check=True)
    single_space_tables(DOCX)
    move_toc_after_cover(DOCX)
    add_page_numbers(DOCX)
    return exhibits


def paginate():
    script = f'''
    tell application "Pages"
      set d to open POSIX file "{DOCX}"
      delay 1
      export d to POSIX file "{PDF}" as PDF
      close d saving no
    end tell
    '''
    subprocess.run(["osascript", "-e", script], check=True,
                   capture_output=True, text=True)
    raw = subprocess.run(["pdftotext", PDF, "-"], check=True,
                         capture_output=True, text=True).stdout.split("\f")
    return raw, [normalise(p) for p in raw]


def normalise(s):
    return re.sub(r"[fitl]", "", re.sub(r"[^a-z0-9]+", "", s.lower()))


def main():
    make_reference()
    exhibits = build()
    raw, pages = paginate()
    total = len([p for p in raw if p.strip()])

    marks = [t for t, _ in CHAPTERS] + ["Tables and figures"]
    at, cursor = {}, 0
    for m in marks:
        needle = normalise(m)[:40]
        hit = next((i for i in range(cursor, len(pages))
                    if needle in pages[i]), None)
        if hit is not None:
            at[m] = hit + 1
            cursor = hit

    print(f"\n{total} pages, double-spaced 12pt Times, "
          f"{len(exhibits)} exhibits at the back\n")
    starts = sorted(at.items(), key=lambda kv: kv[1])
    for n, (name, start) in enumerate(starts):
        end = starts[n + 1][1] - 1 if n + 1 < len(starts) else total
        print(f"  {str(end - start + 1).rjust(3)} pp  {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
