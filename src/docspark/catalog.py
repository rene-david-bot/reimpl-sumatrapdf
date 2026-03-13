from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .types import DocumentRecord


class JsonCatalog:
    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("[]\n", encoding="utf-8")

    def _read(self) -> list[dict[str, Any]]:
        return json.loads(self.path.read_text(encoding="utf-8"))

    def _write(self, rows: list[dict[str, Any]]) -> None:
        self.path.write_text(json.dumps(rows, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    def upsert(self, record: DocumentRecord) -> None:
        rows = self._read()
        payload = record.to_dict()
        for i, row in enumerate(rows):
            if row.get("path") == record.path:
                rows[i] = payload
                self._write(rows)
                return
        rows.append(payload)
        self._write(rows)

    def get(self, path: str) -> dict[str, Any] | None:
        for row in self._read():
            if row.get("path") == path:
                return row
        return None

    def all(self) -> list[dict[str, Any]]:
        return self._read()
