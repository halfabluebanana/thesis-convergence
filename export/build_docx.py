"""
Convert the Obsidian assignment note into a .docx for submission.

Pandoc does not understand Obsidian's wiki syntax, so two things get rewritten
first: image embeds become normal markdown images pointing at this repo's
figures folder, and wiki links become plain text.

Output: export/Descriptive Statistics - Convergence Attribution.docx
"""
import pathlib
import re
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
VAULT = pathlib.Path.home() / (
    "Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian Vault"
)
NOTE = VAULT / "Thesis Assignment - Descriptive Statistics (2026-10-26).md"
FIGS = ROOT / "figures"
OUT = ROOT / "export" / "Descriptive Statistics - Convergence Attribution.docx"

text = NOTE.read_text()

# ![[fig1_human_benchmark.png]]  ->  ![](/abs/path/to/figures/fig1_human_benchmark.png)
text = re.sub(
    r"!\[\[([^\]]+\.png)\]\]",
    lambda m: f"![]({FIGS / m.group(1)})",
    text,
)

# [[Some Note|alias]] or [[Some Note]]  ->  alias / Some Note
text = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", text)
text = re.sub(r"\[\[([^\]]+)\]\]", r"\1", text)

with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as fh:
    fh.write(text)
    tmp = fh.name

subprocess.run(
    [
        "pandoc", tmp,
        "-o", str(OUT),
        "--from", "markdown+pipe_tables+tex_math_dollars",
        "--resource-path", str(FIGS),
        # No --toc: pandoc writes a Word field that renders empty in Google Docs.
        "-V", "mainfont=Helvetica Neue",
    ],
    check=True,
)
print(f"wrote {OUT}")
