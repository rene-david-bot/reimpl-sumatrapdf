from __future__ import annotations

import html
import re
from pathlib import Path
from zipfile import ZipFile

from .intake import infer_format

_TAG_RE = re.compile(r"<[^>]+>")
_WHITESPACE_RE = re.compile(r"\s+")
_IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".tga", ".j2k")


def _normalize_text(raw: str) -> str:
    text = html.unescape(_TAG_RE.sub(" ", raw))
    return _WHITESPACE_RE.sub(" ", text).strip()


def read_preview(path: str | Path, max_chars: int = 400) -> str:
    file_path = Path(path)
    file_format = infer_format(file_path)

    if file_format == "text" or file_format in {"fb2", "chm"}:
        data = file_path.read_text(encoding="utf-8", errors="ignore")
        return _normalize_text(data)[:max_chars]

    if file_format == "epub":
        with ZipFile(file_path) as archive:
            candidates = [
                name
                for name in archive.namelist()
                if name.lower().endswith((".xhtml", ".html", ".htm", ".txt"))
            ]
            if not candidates:
                return "EPUB found, but no readable text sections discovered."
            snippet = archive.read(sorted(candidates)[0]).decode("utf-8", errors="ignore")
            return _normalize_text(snippet)[:max_chars]

    if file_format in {"cbz", "cbt"}:
        with ZipFile(file_path) as archive:
            images = [n for n in archive.namelist() if n.lower().endswith(_IMAGE_EXTS)]
            first = ", ".join(Path(name).name for name in images[:5])
            return f"Archive comic with {len(images)} image pages. First entries: {first}".strip()

    if file_format == "image":
        return "Single image document detected (preview extraction omitted in core mode)."

    return (
        f"{file_format.upper()} recognized. Binary rendering is intentionally outside "
        "this educational clean-room core."
    )
