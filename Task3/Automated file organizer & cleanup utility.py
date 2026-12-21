import os
import shutil
from pathlib import Path

EXTENSION_MAP = {
    ".pdf": "Documents", ".docx": "Documents", ".doc": "Documents",
    ".txt": "Documents", ".xlsx": "Documents", ".pptx": "Documents",
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images",
    ".gif": "Images", ".svg": "Images", ".webp": "Images",
    ".mp4": "Videos", ".mkv": "Videos", ".avi": "Videos", ".mov": "Videos",
    ".zip": "Archives", ".rar": "Archives", ".tar": "Archives", ".gz": "Archives",
    ".py": "Code", ".c": "Code", ".cpp": "Code", ".js": "Code",
    ".html": "Code", ".css": "Code", ".json": "Code",
}

def get_unique_path(dest_path: Path) -> Path:
    """Append a counter if a file with the same name already exists."""
    if not dest_path.exists():
        return dest_path
    counter = 1
    while True:
        candidate = dest_path.with_stem(f"{dest_path.stem}_{counter}")
        if not candidate.exists():
            return candidate
        counter += 1

def organize_directory(target_dir: str):
    base = Path(target_dir).expanduser().resolve()
    if not base.is_dir():
        print(f"Error: '{base}' is not a valid directory.")
        return

    moved_count = 0
    skipped_count = 0
    summary = {}
    script_path = Path(__file__).resolve()

    with os.scandir(base) as entries:
        for entry in entries:
            if not entry.is_file():
                continue

            src = Path(entry.path)
            if src.resolve() == script_path:
                continue

            category = EXTENSION_MAP.get(src.suffix.lower())
            if not category:
                continue

            dest_dir = base / category
            try:
                dest_dir.mkdir(exist_ok=True)
                dest_path = get_unique_path(dest_dir / src.name)
                shutil.move(str(src), str(dest_path))
                moved_count += 1
                summary[category] = summary.get(category, 0) + 1
            except (FileExistsError, PermissionError, OSError) as e:
                print(f"Skipped '{src.name}': {e}")
                skipped_count += 1

    print("\n--- Execution Summary ---")
    print(f"Directory: {base}")
    for cat, count in sorted(summary.items()):
        print(f"  {cat}: {count} file(s)")
    print(f"Total relocated: {moved_count} | Skipped: {skipped_count}")

if __name__ == "__main__":
    organize_directory("~/Downloads")