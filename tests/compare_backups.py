
from pathlib import Path
import tempfile
import shutil
import hashlib
import time
import csv

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results"

FILE_COUNT = 100
CHANGED_FILES = 20
REPETITIONS = 5

def file_hash(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()

def run_experiment(trial):
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)

        original = root / "original"
        baseline = root / "baseline"
        full = root / "full"
        incremental = root / "incremental"

        for folder in [original, baseline, full, incremental]:
            folder.mkdir()

        # Generate initial sample files
        for i in range(1, FILE_COUNT + 1):
            file = original / f"sample_{i:03d}.txt"
            file.write_text(f"Original sample {i}\n" * 100)
            shutil.copy2(file, baseline / file.name)

        # Simulate normal changes to 20 sample files
        for i in range(1, CHANGED_FILES + 1):
            file = original / f"sample_{i:03d}.txt"
            file.write_text(f"Updated sample {i}\n" * 100)

        # Full backup
        start = time.perf_counter()

        for file in original.iterdir():
            shutil.copy2(file, full / file.name)

        full_time = time.perf_counter() - start

        # Incremental backup
        start = time.perf_counter()

        for file in original.iterdir():
            previous = baseline / file.name

            if file_hash(file) != file_hash(previous):
                shutil.copy2(file, incremental / file.name)

        incremental_time = time.perf_counter() - start

        results = []

        for strategy, folder, backup_time in [
            ("Full", full, full_time),
            ("Incremental", incremental, incremental_time)
        ]:
            recovered = root / f"recovered_{strategy}"
            recovered.mkdir()

            # Create harmless damaged test fixtures
            for file in original.iterdir():
                (recovered / file.name).write_text(
                    "SIMULATED DAMAGE - TEST ONLY\n"
                )

            start = time.perf_counter()

            if strategy == "Incremental":
                for file in baseline.iterdir():
                    shutil.copy2(file, recovered / file.name)

            for file in folder.iterdir():
                shutil.copy2(file, recovered / file.name)

            recovery_time = time.perf_counter() - start

            matched = sum(
                file_hash(file) ==
                file_hash(recovered / file.name)
                for file in original.iterdir()
            )

            size = sum(
                file.stat().st_size
                for file in folder.iterdir()
            )

            results.append({
                "trial": trial,
                "strategy": strategy,
                "files_backed_up": len(list(folder.iterdir())),
                "backup_size_bytes": size,
                "backup_time": round(backup_time, 6),
                "recovery_time": round(recovery_time, 6),
                "success_rate": matched / FILE_COUNT * 100
            })

        return results

def main():
    RESULTS_DIR.mkdir(exist_ok=True)
    results = []

    print("=== Backup Strategy Comparison ===")

    for trial in range(1, REPETITIONS + 1):
        rows = run_experiment(trial)
        results.extend(rows)

        for row in rows:
            print(
                f"Trial: {trial} | "
                f"{row['strategy']} | "
                f"Files: {row['files_backed_up']} | "
                f"Size: {row['backup_size_bytes']} bytes | "
                f"Backup: {row['backup_time']:.6f}s | "
                f"Recovery: {row['recovery_time']:.6f}s | "
                f"Success: {row['success_rate']:.2f}%"
            )

    output = RESULTS_DIR / "backup_comparison.csv"

    with output.open("w", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

    print(f"\nResults saved to: {output}")

    passed = all(r["success_rate"] == 100 for r in results)
    print("All tests passed!" if passed else "Recovery test failed!")
    return passed

if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
