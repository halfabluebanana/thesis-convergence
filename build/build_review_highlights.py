#!/usr/bin/env python3
"""Build the thesis with every 21 December edit highlighted, for review.

Same assembly as build_submission_estimate.py — double-spaced, review
appendices stripped, exhibits at the back — but each line this session added
or changed is marked so it shows up highlighted in Pages. Which lines those
are comes from `git diff`, not from a hand-written list, so nothing is missed.

Chapter 8, the references and Appendix E are entirely new. Highlighting them
line by line would be a wall of yellow, so each gets a banner instead.

    python3 build_review_highlights.py
"""

import os
import re
import shutil
import subprocess
import sys
import time
import zipfile

import build_submission_estimate as base

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, ".."))
STEM = "Thesis_ReviewHighlights"
MD = os.path.join(HERE, STEM + ".md")
DOCX = os.path.join(HERE, STEM + ".docx")
REF = os.path.join(HERE, STEM + "_reference.docx")

# pandoc 2.12 does not implement [x]{.mark} for docx, so the highlight goes in
# as a character style that the reference document has to define.
STYLE = (
    '<w:style w:type="character" w:styleId="ReviewEdit">'
    '<w:name w:val="ReviewEdit"/>'
    '<w:rPr><w:highlight w:val="yellow"/><w:b/></w:rPr>'
    '</w:style>'
)
MARK = 'custom-style="ReviewEdit"'

# Diff against the last commit before this session rather than the working
# tree, so the highlights survive committing. Everything from 21 December
# onward sits on top of this.
BASE = os.environ.get("REVIEW_BASE", "d67829e")


def make_review_reference():
    """base.REF plus a yellow-highlight character style."""
    base.make_reference()
    src = zipfile.ZipFile(base.REF)
    with zipfile.ZipFile(REF, "w", zipfile.ZIP_DEFLATED) as out:
        for item in src.infolist():
            data = src.read(item.filename)
            if item.filename == "word/styles.xml":
                x = data.decode("utf-8")
                x = x.replace("</w:styles>", STYLE + "</w:styles>")
                data = x.encode("utf-8")
            out.writestr(item, data)
    src.close()

# Written this session rather than edited; banner instead of highlighting.
WHOLLY_NEW = {
    "Thesis_Ch8_Conclusion_canonical_20261221.md",
    "Thesis_References_canonical_20261221.md",
    "Thesis_AppendixE_AcronymKey_canonical_20261221.md",
}


def added_lines(filename):
    """Lines git reports as added in this file, as exact strings."""
    path = os.path.join("docs", filename)
    out = subprocess.run(
        ["git", "-C", REPO, "diff", "-U0", BASE, "--", path],
        capture_output=True, text=True).stdout
    added = set()
    for line in out.split("\n"):
        if line.startswith("+") and not line.startswith("+++"):
            text = line[1:].strip()
            if text:
                added.add(text)
    return added


def mark(text, added):
    """Wrap each added line in a pandoc highlight span."""
    out = []
    for line in text.split("\n"):
        stripped = line.strip()
        # Table rows cannot carry a span without breaking the table, and
        # blank lines have nothing to mark.
        if not stripped or stripped.startswith("|") or stripped not in added:
            out.append(line)
            continue
        # A heading keeps its hashes outside the span, and a list item keeps
        # its bullet or number. Wrapping the marker turns the item into a
        # paragraph that starts with a literal hyphen, so a changed bullet
        # loses its bullet and runs into the next one.
        m = re.match(r"^(\s*(?:#+|[-*+]|\d+\.)\s+)(.*)$", line)
        if m:
            out.append(f"{m.group(1)}[{m.group(2)}]{{{MARK}}}")
        else:
            out.append(f"[{line}]{{{MARK}}}")
    return "\n".join(out)


def build():
    exhibits = []
    body = [
        "# Review copy — 21 and 22 December edits highlighted",
        "",
        f"*Highlighted text was added or changed since `{BASE}`, the last commit "
        "before this work began. Sections marked ENTIRELY NEW were written from "
        "scratch. Edits inside the stripped review appendices do not appear "
        "here, because the build removes those blocks; they are listed in the "
        "change log instead.*",
        "",
    ]
    counts = {}
    for title, fn in base.CHAPTERS:
        with open(os.path.join(base.DOCS, fn)) as f:
            raw = f.read()
        t = base.strip_draft_note(base.strip_review_appendix(raw))

        if fn in WHOLLY_NEW:
            counts[title] = "all"
            t = re.sub(r"(?m)^# .*\n", f"# {title}\n", t, count=1)
            t = t.replace("\n---\n",
                          "\n---\n\n[**ENTIRELY NEW — written 21 December.**]"
                          "{" + MARK + "}\n", 1)
        else:
            added = added_lines(fn)
            before = t
            t = mark(t, added)
            counts[title] = t.count(MARK)
            if counts[title] == 0 and before != t:
                counts[title] = 0
            t = re.sub(r"(?m)^# .*\n", f"# {title}\n", t, count=1)

        t = base.split_exhibits(t, exhibits, title)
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
                    "--resource-path", base.DOCS,
                    "-o", DOCX, MD], check=True)
    return counts


def main():
    make_review_reference()
    counts = build()
    print(f"\n{DOCX}\n")
    for title, n in counts.items():
        if n == "all":
            print(f"  ENTIRELY NEW   {title}")
        elif n:
            print(f"  {str(n).rjust(3)} marked    {title}")
    # Pages reuses an already-open window instead of re-importing, which
    # silently shows the previous build. Close it before reopening.
    # Pages names documents without the extension, and appends " 2" when it
    # opens a second copy, so match on the stem rather than the filename.
    subprocess.run(["osascript", "-e", f'''
        tell application "Pages"
          repeat with d in (documents whose name starts with "{STEM}")
            close d saving no
          end repeat
        end tell
    '''], capture_output=True, text=True)
    subprocess.run(["open", "-a", "Pages", DOCX], check=True)
    # Pages takes several seconds to import a document this size, and a second
    # `open` issued before the first lands produces a duplicate window. Wait
    # for it to appear rather than returning and letting the caller re-open.
    for _ in range(60):
        time.sleep(1)
        names = subprocess.run(
            ["osascript", "-e",
             'tell application "Pages" to get name of documents'],
            capture_output=True, text=True).stdout
        if STEM in names:
            print(f"  open in Pages: {STEM}")
            break
    else:
        print(f"  WARNING: {STEM} did not appear in Pages; open it by hand")
    return 0


if __name__ == "__main__":
    sys.exit(main())
