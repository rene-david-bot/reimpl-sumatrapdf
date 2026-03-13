from pathlib import Path


class UnsupportedDocumentError(ValueError):
    """Raised when a file format is outside the educational core scope."""


_FORMAT_BY_EXT = {
    ".pdf": "pdf",
    ".epub": "epub",
    ".mobi": "mobi",
    ".azw": "azw",
    ".fb2": "fb2",
    ".chm": "chm",
    ".xps": "xps",
    ".oxps": "oxps",
    ".djvu": "djvu",
    ".djv": "djvu",
    ".cbz": "cbz",
    ".cbr": "cbr",
    ".cbt": "cbt",
    ".cb7": "cb7",
    ".jpg": "image",
    ".jpeg": "image",
    ".png": "image",
    ".gif": "image",
    ".webp": "image",
    ".txt": "text",
    ".md": "text",
}


def infer_format(path: str | Path) -> str:
    suffix = Path(path).suffix.lower()
    file_format = _FORMAT_BY_EXT.get(suffix)
    if not file_format:
        raise UnsupportedDocumentError(f"Unsupported extension: {suffix or '<none>'}")
    return file_format


def supported_extensions() -> list[str]:
    return sorted(_FORMAT_BY_EXT)
