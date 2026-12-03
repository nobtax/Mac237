
from pathlib import Path
import shutil
import time
import hashlib

BASE_DIR = Path(__file__).resolve().parent.parent
BACKUP_DIR = BASE_DIR / "data" / "backup"
RECOVERY_DIR = BASE_DIR / "data" / "simulation"
SOURCE_DIR = BASE_DIR / "data" / "original"

def calculate_hash(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()

def restore_files():
    files = sorted(BACKUP_DIR.glob("sample_*.txt"))

    if not files:
        raise SystemExit("Error: No backup files found.")

    RECOVERY_DIR.mkdir(parents=True, exist_ok=True)

    start_time = time.perf_counter()
    restored = 0

    for file in files:
        shutil.copy2(file, RECOVERY_DIR / file.name)
        restored += 1

    elapsed = time.perf_counter() - start_time

    originals = sorted(SOURCE_DIR.glob("sample_*.txt"))
    matched = 0

    for original in originals:
        recovered = RECOVERY_DIR / original.name

        if recovered.is_file():
            if calculate_hash(original) == calculate_hash(recovered):
                matched += 1

    total = len(originals)
    success_rate = matched / total * 100 if total else 0

    print("=== File Recovery Results ===")
    print(f"Original files: {total}")
    print(f"Files restored: {restored}")
    print(f"Integrity matches: {matched}")
    print(f"Recovery time: {elapsed:.6f} seconds")
    print(f"Recovery success rate: {success_rate:.2f}%")
    print(f"Recovery location: {RECOVERY_DIR}")

    return total > 0 and matched == total

if __name__ == "__main__":
    raise SystemExit(0 if restore_files() else 1)

