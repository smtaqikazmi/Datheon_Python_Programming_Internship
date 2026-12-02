import os
import shutil
from pathlib import Path


# 1. Extension mapping dictionary
EXTENSION_MAP = {
    # Documents
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".xlsx": "Documents",
    ".csv": "Documents",
    ".pptx": "Documents",
    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".webp": "Images",
    # Videos
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".avi": "Videos",
    ".mov": "Videos",
    # Archives
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".tar": "Archives",
    ".gz": "Archives",
    # Code
    ".py": "Code",
    ".js": "Code",
    ".html": "Code",
    ".css": "Code",
    ".json": "Code",
    ".cpp": "Code",
    ".c": "Code",
    ".java": "Code",
}


def get_unique_destination(dest_folder: Path, filename: str) -> Path:
    """Agar usi naam ki file pehle se maujood ho to naya naam banata hai taake takrao na ho."""
    target_path = dest_folder / filename
    if not target_path.exists():
        return target_path

    stem = target_path.stem
    suffix = target_path.suffix
    counter = 1

    while True:
        candidate = dest_folder / f"{stem}_{counter}{suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


def organize_directory(target_dir: str) -> None:
    source_path = Path(target_dir).expanduser().resolve()

    if not source_path.exists() or not source_path.is_dir():
        print(f"[ERROR] Invalid directory path: {source_path}")
        return

    moved_count = 0
    skipped_count = 0
    error_count = 0

    print(f"Starting organization for: {source_path}\n")

    try:
        with os.scandir(source_path) as entries:
            for entry in entries:
                # Sirf files lein, sub-folders ko ignore karein
                if not entry.is_file():
                    continue

                file_path = Path(entry.path)

                # Script apni hi file ko move na kare
                if file_path.resolve() == Path(__file__).resolve():
                    continue

                ext = file_path.suffix.lower()
                category = EXTENSION_MAP.get(ext)

                if not category:
                    skipped_count += 1
                    print(f"[SKIPPED] Unsupported extension '{ext or 'none'}': {file_path.name}")
                    continue

                dest_folder = source_path / category

                try:
                    dest_folder.mkdir(parents=True, exist_ok=True)
                    destination_file = get_unique_destination(dest_folder, file_path.name)

                    if destination_file.exists():
                        raise FileExistsError(f"Destination already exists: {destination_file}")

                    shutil.move(str(file_path), str(destination_file))
                    moved_count += 1
                    print(f"[MOVED] {file_path.name}  -->  {category}/{destination_file.name}")

                except PermissionError:
                    error_count += 1
                    print(f"[PERMISSION ERROR] Could not access/move: {file_path.name}")
                except FileExistsError as e:
                    error_count += 1
                    print(f"[FILE EXISTS ERROR] {e}")
                except OSError as e:
                    error_count += 1
                    print(f"[OS ERROR] Failed moving {file_path.name}: {e}")

    except PermissionError:
        print(f"[PERMISSION ERROR] Cannot scan directory: {source_path}")
        return

    # 5. Formatted execution summary
    print("\n" + "=" * 45)
    print("EXECUTION SUMMARY")
    print("=" * 45)
    print(f"Target Folder     : {source_path}")
    print(f"Total Files Moved : {moved_count}")
    print(f"Skipped Files     : {skipped_count}")
    print(f"Errors Encountered: {error_count}")
    print("=" * 45)


if __name__ == "__main__":
    # Testing ke liye pehle aik alag dummy folder ka path dein, phir asli folder ka path dein
    folder_to_organize = input("Enter the folder path to organize: ").strip().strip('"')
    organize_directory(folder_to_organize)