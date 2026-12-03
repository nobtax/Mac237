
from pathlib import Path
import shutil
import time

BASE_DIR = Path(__file__).resolve().parent.parent
SOURCE_DIR = BASE_DIR / "data" / "original"
BACKUP_DIR = BASE_DIR / "data" / "backup"

def create_backup():
    if not SOURCE_DIR.is_dir():
        print("Error: Original files not found.")
        return

    BACKUP_DIR.mkdir(parents=True, exist_ok=True)

    start_time = time.perf_counter()
    file_count = 0
    total_size = 0

    for file in sorted(SOURCE_DIR.glob("sample_*.txt")):
        if file.is_file() and not file.is_symlink():
            shutil.copy2(file, BACKUP_DIR / file.name)
            file_count += 1
            total_size += file.stat().st_size

    elapsed_time = time.perf_counter() - start_time

    print("=== Backup Results ===")
    print(f"Files backed up: {file_count}")
    print(f"Total size: {total_size} bytes")
    print(f"Backup time: {elapsed_time:.6f} seconds")
    print(f"Backup location: {BACKUP_DIR}")

if __name__ == "__main__":
    create_backup()

