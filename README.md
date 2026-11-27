# OS Resource Management Simulator

A menu-driven Python application that demonstrates and compares common operating-system resource-management algorithms. The simulator includes CPU scheduling, memory allocation, deadlock management, disk scheduling, and a benchmark/reporting module.

## Contents

- [Features](#features)
- [Algorithms covered](#algorithms-covered)
- [Project structure](#project-structure)
- [Requirements](#requirements)
- [Installation](#installation)
- [Running the simulator](#running-the-simulator)
- [Performance analysis](#performance-analysis)
- [Running the tests](#running-the-tests)
- [Benchmark datasets and assumptions](#benchmark-datasets-and-assumptions)
- [Output files](#output-files)
- [Logging](#logging)
- [Limitations](#limitations)

## Features

- Interactive command-line menu for the four OS resource-management modules.
- Implementations of commonly taught CPU, memory, deadlock, and disk algorithms.
- Performance comparisons using fixed benchmark datasets.
- CSV exports and labelled PNG comparison charts.
- Automated unit tests using `pytest`.
- Application logging to a file and the console.
- Bash launcher for Ubuntu/Linux environments.

## Algorithms covered

| Module | Algorithms / functionality |
|---|---|
| CPU scheduling | First Come First Served (FCFS), non-preemptive Shortest Job First (SJF), non-preemptive Priority, Round Robin |
| Memory management | First Fit, Best Fit, Worst Fit |
| Deadlock management | Banker's safety algorithm and deadlock detection |
| Disk scheduling | FCFS, Shortest Seek Time First (SSTF), SCAN, C-SCAN |

## Project structure

```text
OS-Resource-Management-Simulator/
├── main.py                      # Main menu and application entry point
├── modules/
│   ├── cpu_scheduling.py        # CPU scheduling algorithms
│   ├── memory_management.py     # Memory allocation algorithms
│   ├── deadlock.py              # Banker's algorithm and detection
│   └── disk_scheduling.py       # Disk scheduling algorithms
├── reporting/
│   ├── benchmark.py             # Runs benchmark comparisons
│   ├── charts.py                # Creates Matplotlib charts
│   └── export.py                # Exports results to CSV
├── datasets/
│   └── benchmark_datasets.md    # Inputs used by the benchmark
├── results/                    # Generated CSV, PNG, and summary outputs
├── tests/
│   ├── test_cpu.py
│   ├── test_memory.py
│   ├── test_deadlock.py
│   └── test_disk.py
├── utils/
│   └── logger.py                # Logging configuration
├── scripts/
│   └── run.sh                   # Ubuntu/Linux setup and launcher
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.9 or newer (use a currently supported Python release where possible).
- `pip` for installing Python packages.
- Matplotlib for benchmark charts.
- Pytest for running the automated tests.
- Bash and Python 3 for the supplied `scripts/run.sh` launcher (Ubuntu/Linux or WSL).

## Installation

### Windows (PowerShell)

Open a terminal in the project root and run:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, you can use Command Prompt instead:

```bat
venv\Scripts\activate.bat
```

### Ubuntu / Linux / WSL

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Running the simulator

From the project root, with the virtual environment activated:

```bash
python main.py
```

The main menu provides these options:

```text
1. CPU Scheduling
2. Memory Management
3. Deadlock Management
4. Disk Scheduling
5. Performance Analysis and Comparison
6. Exit
```

Enter the number of the module you want to use and follow the prompts displayed by the application.

### Run with the Bash launcher

On Ubuntu/Linux or WSL, from the project root:

```bash
chmod +x scripts/run.sh
./scripts/run.sh
```

The launcher creates a `venv` directory if one does not exist, installs the packages in `requirements.txt`, and starts `main.py`.

## Performance analysis

Select option **5 — Performance Analysis and Comparison** in the main menu to run all benchmark comparisons. You can also run the reporting module directly:

```bash
python -m reporting.benchmark
```

The benchmark runs the following comparisons:

- **CPU scheduling:** average waiting time and average turnaround time.
- **Memory allocation:** number of allocated and unallocated processes, memory utilization, and internal fragmentation.
- **Disk scheduling:** total and average disk-head movement.
- **Deadlock management:** whether the supplied Banker's algorithm example is in a safe state and its safe sequence, when one exists.

The benchmark inputs and configuration are documented in [`datasets/benchmark_datasets.md`](datasets/benchmark_datasets.md). The CSV files and charts are written to `results/`.

## Running the tests

Install the project requirements, then run the tests from the project root:

```bash
python -m pytest -v
```

The test suite is organized by module:

```text
tests/
├── test_cpu.py
├── test_memory.py
├── test_deadlock.py
└── test_disk.py
```

It checks representative algorithm outputs, completion and allocation behavior, safe-state/deadlock cases, and selected invalid or boundary inputs. At the time this README was prepared, the suite completed with **30 passed** in the development environment. Test results may vary if the code or environment is changed.

## Benchmark datasets and assumptions

The benchmark uses a fixed dataset for each module so algorithms within that module are compared using the same input. The complete values are listed in [`datasets/benchmark_datasets.md`](datasets/benchmark_datasets.md).

Important assumptions used by the implementation and benchmark:

- A smaller numeric priority represents a higher priority.
- SJF and Priority scheduling are non-preemptive in this version.
- The benchmark uses a Round Robin time quantum of 2 time units.
- Memory management models fixed-size memory blocks, with at most one process assigned to each block.
- The deadlock safety example uses the available, allocation, and maximum-demand matrices documented in the dataset file.
- Disk cylinders are numbered from `0` through `disk_size - 1` (the benchmark uses 200 cylinders).
- The benchmark starts SCAN and C-SCAN in the rightward direction. Their movement calculations include travel to disk boundaries where required by the algorithm.

## Output files

Running the performance analysis creates or updates these files in `results/`:

| File | Description |
|---|---|
| `cpu_comparison.csv` | CPU scheduling metrics for each algorithm |
| `memory_comparison.csv` | Memory allocation metrics for each strategy |
| `disk_comparison.csv` | Disk head movement metrics and service sequence |
| `deadlock_analysis.csv` | Banker's algorithm safety result |
| `cpu_comparison.png` | CPU waiting-time and turnaround-time chart |
| `memory_comparison.png` | Memory utilization and allocation-rate chart |
| `disk_comparison.png` | Total disk head movement chart |
| `analysis_summary.md` | Written summary of the benchmark observations and limitations |

These results are specific to the supplied benchmark inputs. A single dataset does not prove that an algorithm is universally better than another; results depend on the workload and algorithm configuration.

## Logging

Starting the main application configures a logger. The `logs/` directory is created automatically, and application messages are written to:

```text
logs/application.log
```

The logger records application startup and invalid main-menu selections, as well as messages sent to the configured logger. The log file is generated at runtime and may not exist in a fresh checkout until the application is run.

## Limitations

- This is an educational simulator, not a production operating-system scheduler or memory manager.
- CPU scheduling includes non-preemptive SJF and Priority implementations; preemptive variants are not included in the current menu.
- Memory allocation uses a simplified fixed-block model and does not represent all real-world external-fragmentation behavior.
- Benchmark comparisons use one fixed input dataset per module. Multiple workload sizes and repeated experiments would be needed for broader performance conclusions.
- The project is command-line based; it does not currently provide a graphical user interface.

## Project status

The project includes the core algorithm modules, menu integration, benchmark comparisons, CSV/chart reporting, automated tests, and logging. See the source files and benchmark dataset documentation for implementation details.
