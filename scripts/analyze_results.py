
from pathlib import Path
import csv
from statistics import mean, stdev

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results"

def read_csv(filename):
    with (RESULTS_DIR / filename).open() as file:
        return list(csv.DictReader(file))

def analyze(rows, group_key, metrics, output):
    groups = sorted(set(row[group_key] for row in rows))
    summary = []

    for group in groups:
        selected = [
            row for row in rows
            if row[group_key] == group
        ]

        result = {
            group_key: group,
            "trials": len(selected)
        }

        print(f"\n{group_key}: {group}")
        print(f"Trials: {len(selected)}")

        for metric in metrics:
            values = [
                float(row[metric]) for row in selected
            ]

            average = mean(values)
            deviation = stdev(values) if len(values) > 1 else 0

            result[f"mean_{metric}"] = round(average, 6)
            result[f"sd_{metric}"] = round(deviation, 6)

            print(f"Average {metric}: {average:.6f}")
            print(f"Standard deviation: {deviation:.6f}")

        summary.append(result)

    with (RESULTS_DIR / output).open("w", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=summary[0].keys()
        )
        writer.writeheader()
        writer.writerows(summary)

    print(f"\nSummary saved: {output}")
    return summary

def main():
    print("=== Recovery Performance Analysis ===")

    recovery = read_csv("recovery_results.csv")

    analyze(
        recovery,
        "file_count",
        ["backup_time", "recovery_time", "success_rate"],
        "recovery_summary.csv"
    )

    print("\n=== Backup Strategy Analysis ===")

    comparison = read_csv("backup_comparison.csv")

    summary = analyze(
        comparison,
        "strategy",
        [
            "files_backed_up",
            "backup_size_bytes",
            "backup_time",
            "recovery_time",
            "success_rate"
        ],
        "backup_summary.csv"
    )

    strategies = {
        row["strategy"]: row for row in summary
    }

    full = strategies["Full"]["mean_backup_size_bytes"]
    incremental = strategies["Incremental"]["mean_backup_size_bytes"]

    reduction = (1 - incremental / full) * 100

    print("\n=== Key Finding ===")
    print(f"New backup data reduction: {reduction:.2f}%")

if __name__ == "__main__":
    main()

