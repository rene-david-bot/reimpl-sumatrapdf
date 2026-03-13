from __future__ import annotations

from pathlib import Path

from .catalog import JsonCatalog
from .intake import infer_format
from .positioning import build_state
from .preview import read_preview
from .types import DocumentRecord


class DocSparkCore:
    """Educational reader core: intake, lightweight preview, and reading-state persistence."""

    def inspect(self, path: str) -> dict[str, object]:
        file_path = Path(path)
        if not file_path.exists():
            raise FileNotFoundError(path)
        return {
            "path": str(file_path.resolve()),
            "title": file_path.stem,
            "file_format": infer_format(file_path),
            "size_bytes": file_path.stat().st_size,
            "preview": read_preview(file_path),
        }

    def save_position(
        self,
        path: str,
        catalog_path: str,
        page: int,
        total_pages: int,
        zoom: str = "fit-width",
        view_mode: str = "continuous",
    ) -> dict[str, object]:
        details = self.inspect(path)
        state = build_state(page=page, total_pages=total_pages, zoom=zoom, view_mode=view_mode)
        record = DocumentRecord(
            path=str(details["path"]),
            title=str(details["title"]),
            file_format=str(details["file_format"]),
            size_bytes=int(details["size_bytes"]),
            state=state,
        )
        catalog = JsonCatalog(catalog_path)
        catalog.upsert(record)
        return record.to_dict()

    def get_saved_position(self, path: str, catalog_path: str) -> dict[str, object] | None:
        record = JsonCatalog(catalog_path).get(str(Path(path).resolve()))
        if not record:
            return None
        return record.get("state")
