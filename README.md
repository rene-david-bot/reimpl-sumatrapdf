# DocSpark Core (reimpl-sumatrapdf)

DocSpark Core is a **clean-room educational reimplementation** of selected concepts from SumatraPDF: multi-format document intake, quick preview extraction, and persistent reading-state tracking.

> This project is intentionally limited to a small, testable core and does **not** attempt full parity with SumatraPDF.

## Why this exists
SumatraPDF is a Windows-focused multi-format reader (PDF, EPUB, MOBI, CBZ/CBR, FB2, CHM, XPS, DjVu, etc.).
This repository recreates a subset of those ideas for learning and experimentation while keeping legal and architectural separation from the original codebase.

## Language choice
The original project is primarily C/C++ (with supporting components).
For this educational reimplementation we use **Python 3** to:
- keep the code concise and auditable,
- make cross-platform testing easy,
- generate simple Windows/Linux binaries with GitHub Actions.

## Implemented scope
- Format intake and detection for common document extensions.
- Lightweight preview extraction:
  - text-like files (`.txt`, `.md`, `.fb2`, `.chm`)
  - EPUB text snippets from zipped HTML/XHTML entries
  - CBZ/CBT archive page indexing summary
  - binary-format recognition messages (PDF/MOBI/CBR/XPS/DjVu etc.)
- Reading-state model:
  - page, total pages, normalized progress,
  - zoom and view-mode persistence.
- JSON catalog persistence with upsert + lookup.
- CLI utility (`docspark`) for inspect/preview/save-position/get-position.

## Out of scope (explicit)
- No GUI rendering engine.
- No printing or annotation workflows.
- No DDE/Windows shell integration.
- No advanced search/indexing across full document binaries.

## Install & run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

### CLI examples
```bash
# Inspect metadata + preview
python3 -m docspark.cli inspect ./sample.epub

# Save reading position
python3 -m docspark.cli save-position ./sample.pdf \
  --catalog ./catalog.json \
  --page 12 --total-pages 100 --zoom fit-width --view-mode continuous

# Retrieve reading position
python3 -m docspark.cli get-position ./sample.pdf --catalog ./catalog.json
```

## Tests
```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## License
MIT (see `LICENSE`).
