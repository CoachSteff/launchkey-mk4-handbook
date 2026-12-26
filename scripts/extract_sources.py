"""Extract the Novation PDFs in the repo root to sources/<name>.txt, one marker per page.

The output is copyrighted by Novation and git-ignored. It exists for exact local lookups:

    pip install pymupdf
    python scripts/extract_sources.py
    grep -n "Arp Mutate" sources/*.txt
"""
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "sources"
NAMES = {"user_guide": "user-guide", "programmer": "programmers-reference"}

OUT.mkdir(exist_ok=True)
for pdf in sorted(ROOT.glob("*.pdf")):
    name = next((v for k, v in NAMES.items() if k in pdf.name), pdf.stem)
    with pymupdf.open(pdf) as doc:
        pages = [f"=== {name} p. {i} ===\n{page.get_text().strip()}\n" for i, page in enumerate(doc, 1)]
    (OUT / f"{name}.txt").write_text("\n".join(pages), encoding="utf-8")
    print(f"{pdf.name} -> sources/{name}.txt ({len(pages)} pages)")
