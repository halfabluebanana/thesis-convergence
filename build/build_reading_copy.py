#!/usr/bin/env python3
"""Assemble the canonical chapter files into one reading copy with a linked
table of contents.

Run it twice-over in one go: pass one builds the document with the page column
blank, Pages lays it out and exports a PDF, and pass two reads the real page
numbers back out of that PDF and rebuilds. Pages is the renderer Adeline reads
in, so its pagination is the one worth quoting.

    python3 build_reading_copy.py

Output lands in this folder and is gitignored. Edit the files in ../docs and
rerun; never edit the reading copy itself.
"""

import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(HERE, "..", "docs")
STEM = "Thesis_ReadingCopy_20261217"
MD = os.path.join(HERE, STEM + ".md")
DOCX = os.path.join(HERE, STEM + ".docx")
PDF = os.path.join(HERE, STEM + "_pagination.pdf")

# One entry per source file, in reading order. The title replaces whatever H1
# the file opens with, so the contents list reads as a thesis rather than as a
# pile of working documents.
CHAPTERS = [
    ("ch1", "Chapter 1 — Introduction and research question",
     "Thesis_Ch1_Introduction_canonical_20261217.md", "Drafted — 378 words long"),
    ("ch2", "Chapter 2 — Hypotheses",
     "Thesis_Ch2_Hypotheses_canonical_20261215.md", "Drafted"),
    ("ch3", "Chapter 3 — Literature review",
     "Thesis_Ch3_LitReview_canonical_20261213.md", "Drafted"),
    ("ch4", "Chapter 4 — Data collection and methodology",
     "Thesis_Ch4_Methodology_canonical_20261215.md", "Complete"),
    ("ch56", "Chapters 5 and 6 — Analysis and Results",
     "Thesis_Ch5-6_Analysis_Results_canonical_20261217.md", "Rewritten 15 Dec"),
    ("ch7", "Chapter 7 — Discussion",
     "Thesis_Ch7_Discussion_canonical_20261215.md", "§7.1 only"),
    ("appa", "Appendix A — Power and the design effect (§3.7)",
     "Thesis_S3-7_Power_canonical_20261205.md", "Drafted"),
    ("appb1", "Appendix B1 — Pre-registration (§3.8), 5 December",
     "Thesis_S3-8_PreRegistration_canonical_20261205.md", "Registered before data"),
    ("appb2", "Appendix B2 — Deviations log",
     "Thesis_AppendixB_Deviations_canonical_20261215.md", "Nine deviations"),
]

# Sections worth a status of their own. Keyed on a distinctive fragment of the
# heading, matched case-insensitively.
SECTION_STATUS = {
    "6.3 the registered contrasts": "Repaired 16 Dec — cell-level, not agent-item",
    "7.2 what the control buys": "Stub",
    "7.3 future directions": "Stub",
    "5.5 the dispersion collapse": "Per cell — unaffected by the run-count deviation",
    "5.6 what does clear the null": "Per cell — unaffected",
    "5.7 what the capitulating agents": "Per cell — unaffected",
}

# Rows for work that does not exist yet. They carry no link and no page.
MISSING = [
    ("Abstract", "Not written — write last"),
    ("Chapter 8 — Conclusion", "Does not exist"),
    ("References (~28 sources)", "Not written — six cited from standing need verifying"),
]

PREAMBLE = """# Attributing convergence in agent populations

**Reading copy, assembled from the canonical chapter files.** This is a derived
file. Do not edit it — edit the chapter files in `docs/` and rebuild with
`build/build_reading_copy.py`.

Page numbers below are Pages' own, read back from a layout pass, and they move
whenever the chapters do. Rebuild rather than trust a stale one.

"""


def slug(text):
    """A stable, pandoc-safe anchor."""
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:40] or "x"


def collect():
    """Read every chapter, retitle it, tag each heading with an explicit anchor.

    Returns the body markdown and the contents rows.
    """
    body = []
    rows = []
    for cid, title, fn, status in CHAPTERS:
        path = os.path.join(DOCS, fn)
        with open(path) as f:
            lines = f.read().split("\n")

        seen_first_h1 = False
        n = 0
        for i, line in enumerate(lines):
            m = re.match(r"^(#{1,2}) +(.*?)\s*$", line)
            if not m:
                continue
            level, text = len(m.group(1)), m.group(2)

            if level == 1 and not seen_first_h1:
                # The file's own opening title becomes the chapter title.
                seen_first_h1 = True
                lines[i] = f"# {title} {{#{cid}}}"
                rows.append((1, title, cid, status))
                continue

            n += 1
            anchor = f"{cid}-{n}"

            if "NOT PART OF THE CHAPTER" in text.upper():
                text = f"Review appendix ({title.split(' — ')[0]}) — not part of the chapter"
                lines[i] = f"{'#' * level} {text} {{#{anchor}}}"
                rows.append((level, text, anchor, "Strip before submission"))
                continue

            lines[i] = f"{'#' * level} {text} {{#{anchor}}}"
            st = ""
            low = text.lower()
            for frag, value in SECTION_STATUS.items():
                if low.startswith(frag):
                    st = value
                    break
            rows.append((level, text, anchor, st))

        body.append("\n".join(lines))
        body.append("\n\n---\n\n")
    return "".join(body), rows


def toc_table(rows, pages):
    """Three columns: name linked to its section, page, status."""
    out = ["# Contents {#contents}", "",
           "| Chapter / section | Page | Status |",
           "|:---|---:|:---|"]
    for level, text, anchor, status in rows:
        name = text if level == 1 else f"    {text}"
        name = name.replace("|", "\\|")
        if level == 1:
            name = f"**[{name}](#{anchor})**"
        else:
            name = f"[{name}](#{anchor})"
        page = pages.get(anchor, "")
        out.append(f"| {name} | {page} | {status} |")
    for name, status in MISSING:
        out.append(f"| *{name}* | — | {status} |")
    out.append("")
    out.append("")
    return "\n".join(out)


def normalise(s):
    """Compare text robustly across Pages' PDF export.

    Pages drops some ligature pairs on text extraction, so the same pairs are
    deleted from both sides before comparing.
    """
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", "", s)
    # Pages mangles ligatures on export, and not consistently: "five" comes
    # back as "ive" (just the f lost) while "subtractions" comes back as
    # "subtrac ons" (the whole ti lost). Rather than model that, delete every
    # letter a ligature can involve from both sides. It costs specificity,
    # which the ordered scan in locate() makes up for.
    return re.sub(r"[fitl]", "", s)


def write(body, rows, pages):
    # Start the body on a fresh page, so the contents never shares a page with
    # Chapter 1 and the page numbers stay easy to check by eye.
    page_break = '\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n'
    with open(MD, "w") as f:
        f.write(PREAMBLE + "\n---\n\n" + toc_table(rows, pages) + page_break + body)
    subprocess.run(
        ["pandoc", "-f", "markdown", "-t", "docx", "-o", DOCX, MD],
        check=True)


def paginate():
    """Let Pages lay the document out, then read page numbers off the PDF."""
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
    # No -layout: it interleaves table columns into the surrounding prose and
    # splits headings apart.
    text = subprocess.run(["pdftotext", PDF, "-"],
                          check=True, capture_output=True, text=True).stdout
    return [normalise(p) for p in text.split("\f")]


def locate(rows, pdf_pages):
    """Find the page each heading starts on."""
    # Skip the contents pages themselves, or every heading matches its own
    # table row and the whole document reports as page 3. The last MISSING row
    # is the last line of the table and its wording appears nowhere else, so
    # the body starts on the page after it.
    sentinel = normalise(MISSING[-1][0])
    first_body = 0
    for i, p in enumerate(pdf_pages):
        if sentinel in p:
            first_body = i + 1
    if not first_body:
        raise RuntimeError("could not find the end of the contents table")

    # Headings appear in the PDF in the same order as in the source, so the
    # scan only ever moves forward. That keeps a short, heavily-normalised
    # needle from matching some earlier sentence.
    pages, missed = {}, []
    cursor = first_body
    for level, text, anchor, _ in rows:
        full = normalise(text)
        if not full:
            continue
        # A heading that straddles a page break appears on neither page in
        # full, so fall back to shorter prefixes before giving up.
        for width in (60, 30, 18):
            needle = full[:width]
            hit = next((i for i in range(cursor, len(pdf_pages))
                        if needle in pdf_pages[i]), None)
            if hit is not None:
                pages[anchor] = str(hit + 1)
                cursor = hit
                break
        else:
            # Fall back to the page the previous heading landed on, and say so.
            pages[anchor] = str(cursor + 1)
            missed.append(text)
    return pages, missed


def main():
    body, rows = collect()
    print(f"{len(rows)} headings")

    # Filling the page column changes the column's width, which changes the
    # pagination it was measured from. Start from a same-width placeholder and
    # re-measure until the numbers stop moving.
    pages = {anchor: "000" for _, _, anchor, _ in rows}
    missed = []
    for attempt in range(1, 5):
        write(body, rows, pages)
        try:
            pdf_pages = paginate()
        except subprocess.CalledProcessError as e:
            print("Pages layout failed; page column left as placeholders.",
                  getattr(e, "stderr", ""), file=sys.stderr)
            return 1
        found, missed = locate(rows, pdf_pages)
        print(f"pass {attempt}: {len(rows) - len(missed)}/{len(rows)} located "
              f"over {len(pdf_pages)} pages")
        if found == pages:
            break
        pages = found

    write(body, rows, pages)
    if missed:
        print("no page found for:", "; ".join(missed))
    return 0


if __name__ == "__main__":
    sys.exit(main())
