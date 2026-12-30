#!/usr/bin/env python3
"""Organize files in a folder into extension-based subfolders.

Safe by default: preview planned moves first with --dry-run (the default).
Use --apply to perform the moves. Existing filenames are not overwritten.
"""
from __future__ import annotations
import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".bmp"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"},
    "Spreadsheets": {".csv", ".xls", ".xlsx", ".ods"},
    "Presentations": {".ppt", ".pptx", ".odp"},
    "Audio": {".mp3", ".wav", ".m4a", ".flac", ".aac"},
    "Video": {".mp4", ".mov", ".mkv", ".avi", ".webm"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".c", ".h", ".js", ".html", ".css", ".java", ".cpp"},
}

def category_for(path: Path) -> str:
    suffix = path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if suffix in extensions:
            return category
    return "Other"

def unique_destination(destination: Path) -> Path:
    """Return a non-existing path, adding a numeric suffix if necessary."""
    if not destination.exists():
        return destination
    stem, suffix, parent = destination.stem, destination.suffix, destination.parent
    counter = 1
    while True:
        candidate = parent / f"{stem}_{counter}{suffix}"
        if not candidate.exists():
            return candidate
        counter += 1

def organize(folder: Path, apply: bool = False) -> tuple[int, int]:
    if not folder.exists() or not folder.is_dir():
        raise ValueError(f"Not a folder: {folder}")
    planned = []
    for item in sorted(folder.iterdir()):
        if item.is_file() and item.name != Path(__file__).name:
            target = folder / category_for(item) / item.name
            planned.append((item, unique_destination(target)))
    print(f"{'Applying' if apply else 'Previewing'} {len(planned)} file move(s) in: {folder.resolve()}")
    moved = 0
    for source, destination in planned:
        print(f"  {source.name}  ->  {destination.parent.name}/{destination.name}")
        if apply:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(source), str(destination))
            moved += 1
    if not apply:
        print("\nDry run only. Re-run with --apply to move these files.")
    else:
        print(f"\nDone. Moved {moved} file(s).")
    return len(planned), moved

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Folder whose files should be organized")
    parser.add_argument("--apply", action="store_true", help="Actually move files (default is preview only)")
    args = parser.parse_args()
    try:
        organize(args.folder.expanduser(), apply=args.apply)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
