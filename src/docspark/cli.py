from __future__ import annotations

import argparse
import json

from .core import DocSparkCore


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="docspark",
        description="DocSpark educational clean-room document core",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    inspect_cmd = sub.add_parser("inspect", help="Inspect a document and emit summary JSON")
    inspect_cmd.add_argument("path", help="Path to document")

    preview_cmd = sub.add_parser("preview", help="Extract a lightweight text/index preview")
    preview_cmd.add_argument("path", help="Path to document")

    save_cmd = sub.add_parser("save-position", help="Persist reading position")
    save_cmd.add_argument("path", help="Path to document")
    save_cmd.add_argument("--catalog", required=True, help="Path to JSON catalog")
    save_cmd.add_argument("--page", type=int, required=True)
    save_cmd.add_argument("--total-pages", type=int, required=True)
    save_cmd.add_argument("--zoom", default="fit-width")
    save_cmd.add_argument("--view-mode", default="continuous")

    get_cmd = sub.add_parser("get-position", help="Read persisted position")
    get_cmd.add_argument("path", help="Path to document")
    get_cmd.add_argument("--catalog", required=True, help="Path to JSON catalog")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    core = DocSparkCore()

    if args.command == "inspect":
        payload = core.inspect(args.path)
    elif args.command == "preview":
        payload = {"path": args.path, "preview": core.inspect(args.path)["preview"]}
    elif args.command == "save-position":
        payload = core.save_position(
            args.path,
            catalog_path=args.catalog,
            page=args.page,
            total_pages=args.total_pages,
            zoom=args.zoom,
            view_mode=args.view_mode,
        )
    else:
        payload = core.get_saved_position(args.path, catalog_path=args.catalog)

    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
