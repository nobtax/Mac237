
from pathlib import Path
import csv
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results"
FIGURES_DIR = BASE_DIR / "figures"

FIGURES_DIR.mkdir(exist_ok=True)

plt.rcParams.update({
    "font.size": 11,
    "figure.figsize": (6, 4),
    "pdf.fonttype": 42
})

def read_csv(filename):
    with (RESULTS_DIR / filename).open() as file:
        return list(csv.DictReader(file))

def save_figure(filename):
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / filename, format="pdf")
    plt.close()
    print(f"Generated: {filename}")

# Figure 1: Recovery time by file count

recovery = sorted(
    read_csv("recovery_summary.csv"),
    key=lambda row: int(row["file_count"])
)

counts = [int(row["file_count"]) for row in recovery]

times = [
    float(row["mean_recovery_time"]) * 1000
    for row in recovery
]

errors = [
    float(row["sd_recovery_time"]) * 1000
    for row in recovery
]

plt.figure()
plt.errorbar(
    counts, times, yerr=errors,
    marker="o", capsize=5
)
plt.xlabel("Number of Files")
plt.ylabel("Recovery Time (ms)")
plt.title("Recovery Time by File Count")
plt.xticks(counts)
plt.grid(alpha=0.3)
save_figure("recovery_time.pdf")

# Load backup strategy results

backup = read_csv("backup_summary.csv")
strategies = [row["strategy"] for row in backup]

# Figure 2: Backup time comparison

backup_times = [
    float(row["mean_backup_time"]) * 1000
    for row in backup
]

backup_errors = [
    float(row["sd_backup_time"]) * 1000
    for row in backup
]

plt.figure()
plt.bar(
    strategies, backup_times,
    yerr=backup_errors, capsize=5
)
plt.ylabel("Backup Time (ms)")
plt.title("Full vs. Incremental Backup Time")
save_figure("backup_time_comparison.pdf")

# Figure 3: Storage comparison

sizes = [
    float(row["mean_backup_size_bytes"]) / 1024
    for row in backup
]

plt.figure()
plt.bar(strategies, sizes)
plt.ylabel("New Backup Data (KiB)")
plt.title("Backup Storage Comparison")
save_figure("backup_storage_comparison.pdf")

# Figure 4: Recovery time comparison

recovery_times = [
    float(row["mean_recovery_time"]) * 1000
    for row in backup
]

recovery_errors = [
    float(row["sd_recovery_time"]) * 1000
    for row in backup
]

plt.figure()
plt.bar(
    strategies, recovery_times,
    yerr=recovery_errors, capsize=5
)
plt.ylabel("Recovery Time (ms)")
plt.title("Recovery Time by Backup Strategy")
save_figure("recovery_comparison.pdf")

# Figure 5: Recovery success rate

success_rates = [
    float(row["mean_success_rate"])
    for row in backup
]

plt.figure()
plt.bar(strategies, success_rates)
plt.ylabel("Recovery Success Rate (%)")
plt.title("Recovery Success by Backup Strategy")
plt.ylim(0, 110)

for i, rate in enumerate(success_rates):
    plt.text(i, rate + 1, f"{rate:.1f}%", ha="center")

save_figure("recovery_success.pdf")

print("\nAll five PDF figures generated successfully.")

