
from pathlib import Path
import hashlib

BASE_DIR = Path(__file__).resolve().parent.parent
SOURCE_DIR = BASE_DIR / "data" / "original"
BACKUP_DIR = BASE_DIR / "data" / "backup"

def calculate_hash(file_path):
    return hashlib.sha256(file_path.read_bytes()).hexdigest()

def verify_integrity():
    matched = 0
    mismatched = 0
    missing = 0

    files = sorted(SOURCE_DIR.glob("sample_*.txt"))

    if not files:
        print("Error: No original files found.")
        return False

    for original in files:
        backup = BACKUP_DIR / original.name

        if not backup.is_file():
            missing += 1
            continue

        if calculate_hash(original) == calculate_hash(backup):
            matched += 1
        else:
            mismatched += 1

    total = len(files)
    success_rate = matched / total * 100

    print("=== SHA-256 Integrity Verification ===")
    print(f"Total files: {total}")
    print(f"Matching files: {matched}")
    print(f"Mismatched files: {mismatched}")
    print(f"Missing files: {missing}")
    print(f"Integrity success rate: {success_rate:.2f}%")

    return matched == total

if __name__ == "__main__":
    raise SystemExit(0 if verify_integrity() else 1)

