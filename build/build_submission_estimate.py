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

    def restyle(block, props, drop_spacing=False):
        """Put props into a style, replacing what is already there.

        Inserting alongside the existing <w:rFonts> or <w:spacing> leaves two
        of each in one property set, and the later one wins — which is how the
        body stayed in pandoc's Cambria while the stylesheet said Helvetica.
        """
        block = re.sub(r"<w:rFonts[^>]*/>", "", block)
        block = re.sub(r"<w:sz w:val=\"\d+\"\s*/>", "", block)
        block = re.sub(r"<w:szCs w:val=\"\d+\"\s*/>", "", block)
        if drop_spacing:
            block = re.sub(r"<w:spacing[^>]*/>", "", block)
            if "<w:pPr>" in block:
                block = block.replace("<w:pPr>", "<w:pPr>" + spacing, 1)
            else:
                block = block.replace("<w:style ", "<w:style ", 1).replace(
                    "</w:style>", f"<w:pPr>{spacing}</w:pPr></w:style>", 1)
        if "<w:rPr>" in block:
            return block.replace("<w:rPr>", "<w:rPr>" + props, 1)
        return block.replace("</w:style>", f"<w:rPr>{props}</w:rPr></w:style>", 1)

    src = zipfile.ZipFile(base)
    with zipfile.ZipFile(REF, "w", zipfile.ZIP_DEFLATED) as out:
        for item in src.infolist():
            data = src.read(item.filename)
            if item.filename == "word/styles.xml":
                x = data.decode("utf-8")
                # The document defaults, which everything inherits from.
                x = re.sub(r"<w:rPrDefault>.*?</w:rPrDefault>",
                           f"<w:rPrDefault><w:rPr>{fonts}</w:rPr></w:rPrDefault>",
                           x, flags=re.S)
                # Body styles take the face, the size and double spacing.
                for sid in ("Normal", "BodyText", "FirstParagraph",
                            "Compact", "SourceCode"):
                    m = re.search(
                        rf'<w:style [^>]*w:styleId="{sid}".*?</w:style>',
                        x, re.S)
                    if m:
                        x = x.replace(
                            m.group(0),
                            restyle(m.group(0), fonts, drop_spacing=True), 1)
                # Headings keep their own sizes and spacing, but take the face.
                for sid in ("Heading1", "Heading2", "Heading3", "Heading4",
                            "Heading5", "Heading6", "Title", "Subtitle",
                            "TableCaption", "ImageCaption", "Caption"):
                    m = re.search(
                        rf'<w:style [^>]*w:styleId="{sid}".*?</w:style>',
                        x, re.S)
                    if m:
                        x = x.replace(
                            m.group(0), restyle(m.group(0), heading_font), 1)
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


def single_space_appendices(docx):
    """Single-space the appendices, leaving the chapters double-spaced.

    Runs from the first appendix heading to the exhibits section. The
    chapters and the references keep body spacing.
    """
    single = ('<w:spacing w:line="240" w:lineRule="auto" '
              'w:before="0" w:after="0"/>')

    src = zipfile.ZipFile(docx)
    items = [(i.filename, src.read(i.filename)) for i in src.infolist()]
    src.close()
    with zipfile.ZipFile(docx, "w", zipfile.ZIP_DEFLATED) as out:
        for name, data in items:
            if name == "word/document.xml":
                x = data.decode("utf-8")
                blocks = re.findall(r"<w:p[ >].*?</w:p>|<w:tbl>.*?</w:tbl>",
                                    x, re.S)

                def text_of(b):
                    return "".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>",
                                              b, re.S)).strip()

                start = end = None
                for i, b in enumerate(blocks):
                    t = text_of(b)
                    if start is None and t.startswith("Appendix A"):
                        start = i
                    if start is not None and t == "Tables and figures":
                        end = i
                        break
                if start is not None:
                    for b in blocks[start:end]:
                        if b.startswith("<w:tbl"):
                            continue          # already single-spaced
                        if "<w:pPr>" in b:
                            new = b.replace("<w:pPr>", "<w:pPr>" + single, 1)
                        else:
                            new = b.replace("<w:p>", "<w:p><w:pPr>" + single
                                            + "</w:pPr>", 1)
                        x = x.replace(b, new, 1)
                data = x.encode("utf-8")
            out.writestr(name, data)


def style_tables_and_captions(docx):
    """Tables in 10pt Helvetica with a bold header row; figures in Georgia.

    Both are run-level, so they cannot come from the stylesheet: table cells
    and captions are ordinary body paragraphs and would otherwise take the
    12pt body face.
    """
    table_run = ('<w:rFonts w:ascii="Helvetica" w:hAnsi="Helvetica" '
                 'w:cs="Helvetica"/><w:sz w:val="20"/><w:szCs w:val="20"/>'
                 '<w:color w:val="000000"/>')
    georgia = ('<w:rFonts w:ascii="Georgia" w:hAnsi="Georgia" '
               'w:cs="Georgia"/><w:color w:val="000000"/>')

    def set_runs(fragment, props, bold=False):
        """Give every run in this fragment the given properties."""
        extra = props + ("<w:b/>" if bold else "")

        def fix(m):
            run = m.group(0)
            if "<w:rPr>" in run:
                return run.replace("<w:rPr>", "<w:rPr>" + extra, 1)
            return run.replace("<w:r>", "<w:r><w:rPr>" + extra + "</w:rPr>", 1)

        return re.sub(r"<w:r>.*?</w:r>", fix, fragment, flags=re.S)

    def fix_table(m):
        tbl = m.group(0)
        rows = re.findall(r"<w:tr[ >].*?</w:tr>", tbl, re.S)
        for i, row in enumerate(rows):
            tbl = tbl.replace(row, set_runs(row, table_run, bold=(i == 0)), 1)
        return tbl

    src = zipfile.ZipFile(docx)
    items = [(i.filename, src.read(i.filename)) for i in src.infolist()]
    src.close()
    with zipfile.ZipFile(docx, "w", zipfile.ZIP_DEFLATED) as out:
        for name, data in items:
            if name == "word/document.xml":
                x = data.decode("utf-8")
                x = re.sub(r"<w:tbl>.*?</w:tbl>", fix_table, x, flags=re.S)

                def fix_caption(m):
                    para = m.group(0)
                    text = "".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>",
                                              para, re.S))
                    if re.match(r"^Figure [0-9D]", text.strip()):
                        return set_runs(para, georgia)
                    return para

                x = re.sub(r"<w:p[ >].*?</w:p>", fix_caption, x, flags=re.S)

                # The contents is one paragraph of ninety-odd lines. At body
                # spacing it runs to four pages, so it goes single-spaced.
                single = ('<w:spacing w:line="240" w:lineRule="auto" '
                          'w:before="0" w:after="0"/>')

                def fix_contents(m):
                    para = m.group(0)
                    text = "".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>",
                                              para, re.S))
                    if not text.startswith("Contents") or "<w:br" not in para:
                        return para
                    if "<w:pPr>" in para:
                        return para.replace("<w:pPr>", "<w:pPr>" + single, 1)
                    return para.replace("<w:p>", "<w:p><w:pPr>" + single
                                        + "</w:pPr>", 1)

                x = re.sub(r"<w:p[ >].*?</w:p>", fix_contents, x, flags=re.S)
                data = x.encode("utf-8")
            out.writestr(name, data)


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
PAGE_BREAK = "```{=openxml}\n<w:p><w:r><w:br w:type=\"page\"/></w:r></w:p>\n```"

COVER = "\n\n".join([
    TITLE,
    "Adeline Setiawan AS7429",
    "Columbia QMSS Masters Thesis",
    "Advisor Prof Greg Eirich",
    PAGE_BREAK,
])

# Page numbers, keyed by the chapter title in CHAPTERS. These are measured in
# Pages, so they are only as current as the last pagination run. An entry with
# no number prints a dash.
CONTENTS_PAGES = {
    "Chapter 1 — Introduction and research question": "5",
    "Chapter 2 — Hypotheses": "13",
    "Chapter 3 — Literature review": "19",
    "Chapter 4 — Data collection and methodology": "42",
    "5   Analysis and Interpretation": "61",
    "6   Experimental results": "71",
    "Chapter 7 — Discussion": "79",
    "Chapter 8 — Conclusion": "86",
    "References": "90",
    "Appendix A — Power and the design effect": "94",
    "Appendix B1 — Pre-registration": "97",
    "Appendix B2 — Deviations log": "104",
    "Appendix C — Supplementary results": "108",
    "Appendix D — Supplementary analyses": "109",
    "Appendix E — Acronyms and terms": "121",
}


CONTENTS_LABELS = {
    # The file holds both chapters, so its wrapper heading stands in for
    # Chapter 5 on the contents page.
    "Chapters 5 and 6 — Analysis and Results": "5   Analysis and Interpretation",
}


def contents():
    """The contents page, built from the headings the document actually has.

    Generated rather than written out, so a renamed section cannot leave the
    contents describing a document that no longer exists. A Word TOC field is
    not evaluated on import, which is why this is literal text.
    """
    lines = ["Contents", ""]
    for title, fn in CHAPTERS:
        with open(os.path.join(DOCS, fn)) as f:
            body = strip_draft_note(strip_review_appendix(f.read()))
        def entry(label):
            page = CONTENTS_PAGES.get(label, "—")
            left = CONTENTS_LABELS.get(
                label, re.sub(r"^Chapters? ", "", label).replace(" — ", "   "))
            lines.append(f"{left}{' ' * max(3, 58 - len(left))}{page}")

        heads = re.findall(r"(?m)^# .*", body)
        # One file holds two chapters behind an unnumbered wrapper. There,
        # each numbered heading is its own contents line. Everywhere else the
        # file is one chapter and takes the title from CHAPTERS.
        split_file = len(heads) > 1 and not re.match(r"^# \d+\. ", heads[0])
        if not split_file:
            entry(title)
        first = True
        for line in body.split("\n"):
            h1 = re.match(r"^# +(\d+)\. +(.*)", line)
            if h1:
                if split_file:
                    if not first:
                        lines.append("")
                    entry(f"{h1.group(1)}   {h1.group(2).strip()}")
                    first = False
                continue
            m = re.match(r"^## +(.*)", line)
            if m:
                lines.append(f"    {m.group(1).strip()}")
        lines.append("")
    return "\n".join(lines).rstrip()


# Superseded by contents(), kept so the written structure is recoverable.
CONTENTS_ENTRIES_WRITTEN = """\
Contents

1   Introduction                                             1
    1.1  Research question
    1.2  Experimental approach
    1.3  Principal findings
    1.4  Contribution

2   Hypotheses                                               7
    2.1  Registered hypotheses
    2.2  Equivalence testing
    2.3  Outcomes of the registered hypotheses

3   Literature review                                       12
    3.1  Social influence, reinforcement and algorithmic monoculture
    3.2  Wisdom of crowds and advice-taking
    3.3  Social influence in multi-agent LLM populations
    3.4  Network exposure, adoption and the unit of inference
    3.5  Estimation and statistical inference
    3.6  Contribution relative to existing literature

4   Data collection and methodology                         32
    4.1  Experimental design
    4.2  Task and item set
    4.3  Agents and heterogeneity
    4.4  Outcomes and coding
    4.5  Estimands and units of inference
    4.6  Estimation
    4.7  Power and the design effect
    4.8  Pre-registration and stopping criteria
    4.9  Variables, configuration and data collection

5   Analysis                                                47
    5.1  Overview of the analysis
    5.2  The severed floor
    5.3  Revision in the absence of peer exposure
    5.4  The hypotheses
    5.5  Convergence relative to the averaging null
    5.6  Discrete adoption
    5.7  Accuracy and the adoption of modal estimates
    5.8  Temperature and persona-induced heterogeneity
    5.9  Implications for model monoculture
    5.10 The contamination control
    5.11 Comparison with human estimates
    5.12 Implications for the experimental design
    5.13 Limitations

6   Results                                                 57
    6.1  The four runs
    6.2  Primary outcome: Weight of Advice
    6.3  The registered contrasts
    6.4  Robustness: the threshold surface
    6.5  Revision
    6.6  Dispersion across agents
    6.7  How far the planted claim travelled
    6.8  Accuracy against the human benchmark
    6.9  Kill criteria

7   Discussion                                              68
    7.1  A measured value where the literature carries an assumption
    7.2  What the control buys, and what it does not
    7.3  Future directions

References                                                  71

Appendix A   Power and the design effect                    74
    3.7.1  Why this section is not a sample-size calculation
    3.7.2  The asymmetry between the floor and the arm contrasts
    3.7.3  Where ten runs per arm comes from
    3.7.4  The few-clusters problem
    3.7.5  Post-pilot: the stand-in power calculation for H3

Appendix B   Pre-registration and deviations log            80
    B.1  What was registered, and when
    B.2  Deviations, in date order
    B.3  Two readings withdrawn after being recorded
    B.4  Standing rules that were not deviated from

Appendix C   Supplementary results                          88
    C.1  Item-by-item comparison against the averaging null
    C.2  Sign-test specification and the treatment of ties
    C.3  Sensitivity of the averaging null to weight, scale and decoding noise
    C.4  L6: the eight severed observations with WOA above 1

Appendix D   Supplementary analyses                         94
    D.1  Independent revision, direct exposure and registered analyses
    D.2  Supplementary dispersion-null analyses
    D.3  Supplementary discrete-adoption analyses
    D.4  Supplementary accuracy and exposure analyses
    D.5  Seed placement and WOA sensitivity
    D.6  Additional heterogeneity and contamination-control results
    D.7  Supplementary human benchmark comparison
    D.8  Additional methodological limitations and reproducibility"""

def contents_block():
    return "\n".join(
        "| " + line if line.strip() else "|"
        for line in contents().split("\n")
    ) + "\n\n" + PAGE_BREAK


def build():
    exhibits = []
    body = [COVER, "", contents_block(), ""]
    for title, fn in CHAPTERS:
        with open(os.path.join(DOCS, fn)) as f:
            t = strip_draft_note(strip_review_appendix(f.read()))
        # Chapters 5 and 6 share a file behind an unnumbered wrapper heading.
        # Drop the wrapper so each is its own chapter rather than a part title
        # with two chapters under it. Every other file has a single heading,
        # which takes the chapter title.
        heads = re.findall(r"(?m)^# .*", t)
        if len(heads) > 1 and not re.match(r"^# \d+\. ", heads[0]):
            t = t.replace(heads[0] + "\n", "", 1)
        else:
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
                    "-o", DOCX, MD], check=True)
    single_space_tables(DOCX)
    single_space_appendices(DOCX)
    style_tables_and_captions(DOCX)
    add_page_numbers(DOCX)
    return exhibits


def paginate():
    # A one-second delay is not enough for a document this long: export comes
    # back "doesn't understand the export message" while the import is still
    # running. Retry until it takes.
    script = f'''
    tell application "Pages"
      set d to open POSIX file "{DOCX}"
      set ok to false
      repeat 60 times
        delay 2
        try
          export d to POSIX file "{PDF}" as PDF
          set ok to true
          exit repeat
        end try
      end repeat
      close d saving no
      if not ok then error "export never succeeded"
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
