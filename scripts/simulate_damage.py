
from pathlib import Path
import time

BASE_DIR = Path(__file__).resolve().parent.parent
SOURCE_DIR = BASE_DIR / "data" / "original"
SIMULATION_DIR = BASE_DIR / "data" / "simulation"

def simulate_damage():
    files = sorted(SOURCE_DIR.glob("sample_*.txt"))

    if not files:
        raise SystemExit("Error: No sample files found.")

    SIMULATION_DIR.mkdir(parents=True, exist_ok=True)

    start_time = time.perf_counter()
    affected = 0

    for file in files:
        # Create a harmless simulated damaged file.
        # Original files and backups remain untouched.
        damaged_file = SIMULATION_DIR / file.name

        damaged_file.write_text(
            "SIMULATED FILE DAMAGE - TEST ONLY\n",
            encoding="utf-8"
        )

        affected += 1

    elapsed = time.perf_counter() - start_time

    print("=== File Damage Simulation ===")
    print(f"Total sample files: {len(files)}")
    print(f"Simulated damaged files: {affected}")
    print(f"Simulation time: {elapsed:.6f} seconds")
    print(f"Simulation directory: {SIMULATION_DIR}")
    print("Original files and backups remain unchanged.")

if __name__ == "__main__":
    simulate_damage()
