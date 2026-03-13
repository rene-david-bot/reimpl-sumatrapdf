from .types import ReadingState

_ALLOWED_VIEW_MODES = {
    "single-page",
    "continuous",
    "facing",
    "continuous-facing",
    "book",
    "continuous-book",
}


def normalize_page(page: int, total_pages: int) -> tuple[int, int, float]:
    total = max(1, int(total_pages))
    normalized_page = min(max(1, int(page)), total)
    progress = 0.0 if total == 1 else (normalized_page - 1) / (total - 1)
    return normalized_page, total, progress


def build_state(
    page: int,
    total_pages: int,
    zoom: str = "fit-width",
    view_mode: str = "continuous",
) -> ReadingState:
    normalized_page, normalized_total, progress = normalize_page(page, total_pages)
    selected_view = view_mode if view_mode in _ALLOWED_VIEW_MODES else "continuous"
    return ReadingState(
        page=normalized_page,
        total_pages=normalized_total,
        progress=round(progress, 6),
        zoom=zoom,
        view_mode=selected_view,
    )
