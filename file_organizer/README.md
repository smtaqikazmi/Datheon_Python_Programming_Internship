# Automated File Organizer & Cleanup Utility

A Python automation script that scans a target directory (such as `Downloads`), categorizes files by extension into subfolders (`Documents`, `Images`, `Videos`, `Archives`, `Code`), avoids naming collisions, handles permission/OS errors safely, and prints an execution summary.

## Features
- Scans directory files using `os.scandir()` and `pathlib`.
- Dynamically creates category subfolders (`Documents`, `Images`, `Videos`, `Archives`, `Code`) as needed.
- Moves files safely using `shutil.move()` and prevents overwriting existing files by renaming duplicates (`filename_1.ext`).
- Catches `PermissionError`, `FileExistsError`, and `OSError` without crashing.
- Displays a formatted execution summary showing moved, skipped, and error counts.

## Requirements
- Python 3.x (uses built-in modules only: `os`, `shutil`, `pathlib`)

## How to Run
1. Open a terminal in the project folder.
2. Run the script:
   ```bash
   python organizer.py