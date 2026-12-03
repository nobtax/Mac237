
from pathlib import Path
import tempfile
import shutil
import hashlib
import time
import csv

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results"

FILE_COUNTS = [10, 50, 100]
REPETITIONS = 5

def calculate_hash(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()

def run_experiment(count, trial):
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)

        original = root / "original"
        backup = root / "backup"
        simulation = root / "simulation"

        for directory in [original, backup, simulation]:
            directory.mkdir()

        # Generate disposable sample files
        for i in range(1, count + 1):
            file = original / f"sample_{i:03d}.txt"
            file.write_text(
                f"Sample file {i}\n" * 100,
                encoding="utf-8"
            )

        # Measure full backup time
        start = time.perf_counter()

        for file in original.iterdir():
            shutil.copy2(file, backup / file.name)

        backup_time = time.perf_counter() - start

        # Create simulated damaged files
        for file in original.iterdir():
            damaged = simulation / file.name
            damaged.write_text(
                "SIMULATED DAMAGE - TEST ONLY\n"
            )

        # Measure recovery time
        start = time.perf_counter()

        for file in backup.iterdir():
            shutil.copy2(file, simulation / file.name)

        recovery_time = time.perf_counter() - start

        # Verify recovered file integrity
        matched = 0

        for file in original.iterdir():
            recovered = simulation / file.name

            if recovered.is_file():
                if calculate_hash(file) == calculate_hash(recovered):
                    matched += 1

        success_rate = matched / count * 100

        return {
            "file_count": count,
            "trial": trial,
            "backup_time": round(backup_time, 6),
            "recovery_time": round(recovery_time, 6),
            "matched_files": matched,
            "success_rate": success_rate
        }

def main():
    RESULTS_DIR.mkdir(exist_ok=True)
    results = []

    print("=== Automated Recovery Testing ===")

    for count in FILE_COUNTS:
        for trial in range(1, REPETITIONS + 1):
            result = run_experiment(count, trial)
            results.append(result)

            print(
                f"Files: {count:3d} | "
                f"Trial: {trial} | "
                f"Backup: {result['backup_time']:.6f}s | "
                f"Recovery: {result['recovery_time']:.6f}s | "
                f"Success: {result['success_rate']:.2f}%"
            )

    output = RESULTS_DIR / "recovery_results.csv"

    with output.open("w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

    print(f"\nTotal experiments: {len(results)}")
    print(f"Results saved to: {output}")

    passed = all(r["success_rate"] == 100 for r in results)
    print("All recovery tests passed!" if passed else "Recovery test failed!")

    return passed

if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)

