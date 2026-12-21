from pathlib import Path
import shutil

SOURCE = Path.home() / "Downloads"
DRY_RUN = True

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".heic", ".webp"},
    "Documents": {".pdf", ".docx", ".txt", ".md", ".html", ".xlsx", ".ods", ".csv", ".pptx"},
    "Videos": {".mp4", ".mov", ".mkv", ".webm", ".avi"}
}

def scan(folder):
    return [f for f in folder.iterdir() if f.is_file()]

def get_category(path):
    ext = path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Other"

def unique_destination(dest_folder, filename):
    candidate = dest_folder / filename
    if not candidate.exists():
        return candidate 

    stem = candidate.stem
    suffix = candidate.suffix
    count = 1
    while candidate.exists():
        candidate = dest_folder / f"{stem} ({count}){suffix}"
        count+=1
    return candidate

def move_file(path, base_folder):
    category = get_category(path)
    dest_folder = base_folder / category
    destination = unique_destination(dest_folder, path.name)

    if DRY_RUN:
        print(f"Would move: {path.name} -> {category}/")
    else:
        dest_folder.mkdir(exist_ok=True)
        shutil.move(path, destination)
        print(f"Moved: {path.name} -> {destination}")

if __name__ == "__main__":
    for f in scan(SOURCE):
        move_file(f, SOURCE)
