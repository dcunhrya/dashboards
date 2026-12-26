#!/usr/bin/env python3
"""Publish a self-contained HTML dashboard to GitHub Pages."""

import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
from pathlib import Path

BASE_URL = "https://dcunhrya.github.io/dashboards"


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", text.strip().lower()).strip("-")
    return slug or "dashboard"


def main() -> None:
    parser = argparse.ArgumentParser(description="Publish an HTML dashboard and push to GitHub Pages.")
    parser.add_argument("html_file", help="Path to a self-contained .html file")
    parser.add_argument("--title", required=True, help="Display title on the index page")
    parser.add_argument("--desc", default="", help="Short description")
    parser.add_argument("--tag", action="append", default=[], help="Tag (repeatable)")
    parser.add_argument("--slug", default="", help="Optional URL filename slug (without .html)")
    parser.add_argument("--no-push", action="store_true", help="Copy and update index without committing/pushing")
    args = parser.parse_args()

    repo = Path(__file__).resolve().parent
    src = Path(args.html_file).expanduser().resolve()
    if not src.exists():
        raise SystemExit(f"File not found: {src}")

    slug = slugify(args.slug or args.title)
    dest_dir = repo / "d"
    dest_dir.mkdir(exist_ok=True)
    dest = dest_dir / f"{slug}.html"
    shutil.copy2(src, dest)

    rel_path = f"d/{slug}.html"
    manifest_path = repo / "dashboards.json"
    entries = json.loads(manifest_path.read_text()) if manifest_path.exists() else []
    entries = [e for e in entries if e.get("path") != rel_path]
    entries.insert(
        0,
        {
            "title": args.title,
            "path": rel_path,
            "date": dt.date.today().isoformat(),
            "description": args.desc,
            "tags": args.tag,
        },
    )
    manifest_path.write_text(json.dumps(entries, indent=2) + "\n")

    if not args.no_push:
        subprocess.run(["git", "-C", str(repo), "add", rel_path, "dashboards.json"], check=True)
        subprocess.run(["git", "-C", str(repo), "commit", "-m", f"dashboard: {args.title}"], check=True)
        subprocess.run(["git", "-C", str(repo), "push"], check=True)

    print(f"Dashboard URL: {BASE_URL}/{rel_path}")
    print(f"Index URL:     {BASE_URL}/")


if __name__ == "__main__":
    main()
