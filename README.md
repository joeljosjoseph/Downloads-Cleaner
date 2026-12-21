# Downloads Cleaner

A small Python script that tidies a Downloads folder by sorting files into category folders (Images, Documents, Videos, and so on).

## Features

- Scans the top level of a folder (subfolders are left alone)
- Sorts files into category folders based on file extension, case-insensitively (`.JPG` and `.jpg` are treated the same)
- Never overwrites: if a file with the same name already exists in the destination, the new one is saved as `name (1).ext`, `name (2).ext`, and so on
- Dry-run mode (on by default) prints what would happen without touching any files

## Requirements

- Python 3.8 or newer
- No third-party packages (standard library only: `pathlib`, `shutil`)

## Usage

1. Open `cleaner.py` and set `SOURCE` to the folder you want to clean. While testing, use a copy of a messy folder:

   ```python
   SOURCE = Path("test_downloads")
   ```

   For your real Downloads folder on Windows:

   ```python
   SOURCE = Path.home() / "Downloads"
   ```

2. Run a dry run first (`DRY_RUN = True`) and read the output:

   ```
   python cleaner.py
   ```

   You will see lines like:

   ```
   Would move: vacation.JPG -> Images/
   ```

3. When the output looks right, set `DRY_RUN = False` and run again to move the files.

## Categories

Categories live in the `CATEGORIES` dictionary at the top of `cleaner.py`. Each category maps to a set of extensions. Anything that does not match goes to `Other`. To add a file type, add its extension to the right set.

## How it works

| Function | Purpose |
| --- | --- |
| `scan(folder)` | Returns the files (not folders) at the top level of a folder |
| `get_category(path)` | Returns the category name for a file, or `"Other"` |
| `unique_destination(dest_folder, filename)` | Returns a destination path that does not already exist |
| `move_file(path, base_folder)` | Moves a file into its category folder, or just prints in dry-run mode |

## Safety tips

- Always run with `DRY_RUN = True` first
- Test on a copy of a messy folder before pointing it at your real Downloads
- Do not run it while downloads are in progress, since partly downloaded files may be moved

## Planned improvements

- [ ] Skip in-progress and system files (`.crdownload`, `.part`, `.tmp`, `desktop.ini`)
- [ ] Per-file error handling so one locked file does not stop the run
- [ ] Log every move to a file, with undo support
- [ ] Command-line options with `argparse` (for example `--execute` instead of editing `DRY_RUN`)
- [ ] Optional date-based subfolders (`Images/2026/12/`)
- [ ] Duplicate detection by content hash (postponed)