
# Experimental Methodology

## Research Objective

Evaluate the effectiveness and performance of full
and incremental backup strategies following
simulated file damage.

## Experimental Environment

- Operating system: Kali Linux
- Environment: Virtual machine
- Programming language: Python 3
- Integrity verification: SHA-256
- Visualization: Matplotlib
- Dataset: Synthetically generated text files

## Experiment 1: Recovery Performance

File counts:
- 10 files
- 50 files
- 100 files

Each workload is repeated five times, producing
15 experimental measurements.

## Experiment 2: Backup Strategy Comparison

- Initial dataset: 100 files
- Modified files: 20
- Modification rate: 20%
- Strategies: Full and incremental backup
- Repetitions: Five per strategy
- Total measurements: 10

## Evaluation Metrics

- Backup execution time
- Recovery execution time
- Newly copied backup data in bytes
- Number of files successfully recovered
- SHA-256 integrity verification
- Recovery success percentage

## Statistical Analysis

Mean and sample standard deviation are calculated
for each experimental group.

## Safety Controls

- Synthetic test data only
- Separate experimental directories
- No actual malware
- Original files retained as ground truth

## Limitations

- Single virtual machine
- Small synthetic dataset
- Limited number of repetitions
- Local backup storage
- No actual ransomware execution
- Incremental storage measurements exclude the
  initial full backup
- Fixed backup strategy execution order

