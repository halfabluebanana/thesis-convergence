#!/usr/bin/env python3
"""Open one chapter in Pages, with this session's edits highlighted.

For copying corrected passages across into a hand-edited Pages draft. Unlike
the full review build, tables and figures stay where they belong in the prose
rather than being pulled to the back, because the point here is to read a
passage in place and paste it.

    python3 build_chapter_copy.py 1
    python3 build_chapter_copy.py 5      # the Chapters 5 and 6 file
    python3 build_chapter_copy.py 8
    python3 build_chapter_copy.py list
"""

import os
import re
import subprocess
import sys
import time

import build_submission_estimate as base
import build_review_highlights as hi

HERE = os.path.dirname(os.path.abspath(__file__))

# Which CHAPTERS entry each shorthand selects.
KEYS = {
    "1": "Thesis_Ch1_Introduction_canonical_20261217.md",
    "2": "Thesis_Ch2_Hypotheses_canonical_20261215.md",
    "3": "Thesis_Ch3_LitReview_canonical_20261213.md",
    "4": "Thesis_Ch4_Methodology_canonical_20261215.md",
    "5": "Thesis_Ch5-6_Analysis_Results_canonical_20261217.md",
    "6": "Thesis_Ch5-6_Analysis_Results_canonical_20261217.md",
    "7": "Thesis_Ch7_Discussion_canonical_20261215.md",
    "8": "Thesis_Ch8_Conclusion_canonical_20261221.md",
    "refs": "Thesis_References_canonical_20261221.md",
    "e": "Thesis_AppendixE_AcronymKey_canonical_20261221.md",
}


def build(key):
    fn = KEYS[key]
    title = next((t for t, f in base.CHAPTERS if f == fn), fn)
    stem = f"Chapter_{key}_highlighted"
    md = os.path.join(HERE, stem + ".md")
    docx = os.path.join(HERE, stem + ".docx")

    with open(os.path.join(base.DOCS, fn)) as f:
        t = base.strip_draft_note(base.strip_review_appendix(f.read()))

    if fn in hi.WHOLLY_NEW:
        marked = 0
        banner = ("\n---\n\n[**ENTIRELY NEW — written this session.**]"
                  "{" + hi.MARK + "}\n")
        t = t.replace("\n---\n", banner, 1)
    else:
        t = hi.mark(t, hi.added_lines(fn))
        marked = t.count(hi.MARK)

    header = (f"# {title}\n\n*Highlighted text changed since `{hi.BASE}`. "
              "Exhibits are left in place for reading, not moved to the "
              "back.*\n\n")
    t = re.sub(r"(?m)^# .*\n", "", t, count=1)
    with open(md, "w") as f:
        f.write(header + t)

    hi.make_review_reference()
    subprocess.run(["pandoc", "-f", "markdown", "-t", "docx",
                    "--resource-path", base.DOCS,
                    "--reference-doc", hi.REF, "-o", docx, md], check=True)
    return docx, stem, title, marked


def main():
    if len(sys.argv) < 2 or sys.argv[1] == "list":
        print("keys:", ", ".join(KEYS))
        return 0
    key = sys.argv[1]
    if key not in KEYS:
        print(f"unknown key {key!r}; try one of: {', '.join(KEYS)}")
        return 1

    docx, stem, title, marked = build(key)
    print(f"\n{title}")
    print(f"  {marked} highlighted passage(s)")
    print(f"  {docx}")

    subprocess.run(["osascript", "-e", f'''
        tell application "Pages"
          repeat with d in (documents whose name starts with "{stem}")
            close d saving no
          end repeat
        end tell
    '''], capture_output=True, text=True)
    subprocess.run(["open", "-a", "Pages", docx], check=True)
    for _ in range(60):
        time.sleep(1)
        names = subprocess.run(
            ["osascript", "-e",
             'tell application "Pages" to get name of documents'],
            capture_output=True, text=True).stdout
        if stem in names:
            print(f"  open in Pages: {stem}")
            return 0
    print(f"  WARNING: {stem} did not appear in Pages; open it by hand")
    return 0


if __name__ == "__main__":
    sys.exit(main())
