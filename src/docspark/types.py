from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ReadingState:
    page: int = 1
    total_pages: int = 1
    progress: float = 0.0
    zoom: str = "fit-width"
    view_mode: str = "continuous"
    updated_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )


@dataclass
class DocumentRecord:
    path: str
    title: str
    file_format: str
    size_bytes: int
    state: ReadingState | None = None

    def to_dict(self) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "path": self.path,
            "title": self.title,
            "file_format": self.file_format,
            "size_bytes": self.size_bytes,
        }
        if self.state:
            payload["state"] = self.state.__dict__.copy()
        return payload
