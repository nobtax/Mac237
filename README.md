
## Technical Implementation

### Overview
This project evaluates full and incremental backup
strategies against simulated ransomware-related
file damage in a controlled Kali Linux environment.

### Technologies
- Kali Linux
- Python 3
- SHA-256
- Matplotlib
- Git and GitHub
- LaTeX (Springer LNCS)

### Environment Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Running the Experiment

```bash
python3 scripts/generate_files.py
python3 scripts/backup.py
python3 scripts/verify_integrity.py
python3 scripts/simulate_damage.py
python3 scripts/restore.py
```

### Automated Testing

```bash
python3 tests/test_recovery.py
python3 tests/compare_backups.py
```

### Results and Figures

```bash
python3 scripts/analyze_results.py
python3 scripts/generate_figures.py
```

### Repository Structure

- scripts/ - Python implementation
- tests/ - Automated experiments
- results/ - Raw and summarized CSV results
- figures/ - Vector PDF research figures
- docs/ - Technical documentation
- docs/screenshots/ - Implementation evidence
- paper/ - LaTeX research manuscript

### Safety and Limitations

No real ransomware is used. All experiments operate
on synthetic, disposable test files. The experiment
evaluates backup and recovery performance rather
than resistance to an actual ransomware attack.

# Mac237
Ransomware Defense and Recovery Planning
