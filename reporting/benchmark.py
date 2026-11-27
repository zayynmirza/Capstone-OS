from pathlib import Path

from modules.cpu_scheduling import (
    fcfs, sjf_non_preemptive, priority_non_preemptive, round_robin
)
from modules.memory_management import allocate_memory
from modules.disk_scheduling import fcfs as disk_fcfs, sstf, scan, c_scan
from modules.deadlock import bankers_algorithm
from reporting.export import export_rows
from reporting.charts import create_comparison_charts


BASE_DIR = Path(__file__).resolve().parents[1]
RESULTS_DIR = BASE_DIR / "results"

CPU_DATA = [
    {"pid": "P1", "arrival_time": 0, "burst_time": 7, "priority": 3},
    {"pid": "P2", "arrival_time": 2, "burst_time": 4, "priority": 1},
    {"pid": "P3", "arrival_time": 4, "burst_time": 1, "priority": 4},
    {"pid": "P4", "arrival_time": 5, "burst_time": 4, "priority": 2},
    {"pid": "P5", "arrival_time": 6, "burst_time": 6, "priority": 5},
]
TIME_QUANTUM = 2

MEMORY_BLOCKS = [100, 500, 200, 300, 600]
MEMORY_PROCESSES = [212, 417, 112, 426]

DISK_REQUESTS = [82, 170, 43, 140, 24, 16, 190]
DISK_HEAD = 50
DISK_SIZE = 200
DISK_DIRECTION = "right"


def run_cpu_benchmark():
    algorithms = {
        "FCFS": fcfs(CPU_DATA),
        "SJF": sjf_non_preemptive(CPU_DATA),
        "Priority": priority_non_preemptive(CPU_DATA),
        "Round Robin": round_robin(CPU_DATA, TIME_QUANTUM),
    }
    rows = []
    for name, result in algorithms.items():
        rows.append({
            "algorithm": name,
            "average_waiting_time": round(result["average_waiting_time"], 2),
            "average_turnaround_time": round(result["average_turnaround_time"], 2),
        })
    return rows


def run_memory_benchmark():
    rows = []
    for strategy, label in [
        ("first", "First Fit"),
        ("best", "Best Fit"),
        ("worst", "Worst Fit"),
    ]:
        result = allocate_memory(MEMORY_BLOCKS, MEMORY_PROCESSES, strategy)
        allocated = len(MEMORY_PROCESSES) - result["unallocated_processes"]
        fragments = [
            x["fragmentation"] for x in result["allocations"]
            if x["fragmentation"] is not None
        ]
        rows.append({
            "algorithm": label,
            "allocated_processes": allocated,
            "total_processes": len(MEMORY_PROCESSES),
            "unallocated_processes": result["unallocated_processes"],
            "memory_utilization_percent": round(result["utilization_percent"], 2),
            "internal_fragmentation": sum(fragments),
        })
    return rows


def run_disk_benchmark():
    algorithms = {
        "FCFS": disk_fcfs(DISK_REQUESTS, DISK_HEAD),
        "SSTF": sstf(DISK_REQUESTS, DISK_HEAD),
        "SCAN": scan(DISK_REQUESTS, DISK_HEAD, DISK_SIZE, DISK_DIRECTION),
        "C-SCAN": c_scan(DISK_REQUESTS, DISK_HEAD, DISK_SIZE, DISK_DIRECTION),
    }
    rows = []
    for name, result in algorithms.items():
        rows.append({
            "algorithm": name,
            "total_head_movement": result["total_head_movement"],
            "average_head_movement": round(result["average_head_movement"], 2),
            "service_sequence": " -> ".join(map(str, result["sequence"])),
        })
    return rows


def run_deadlock_demo():
    available = [3, 3, 2]
    allocation = [
        [0, 1, 0],
        [2, 0, 0],
        [3, 0, 2],
        [2, 1, 1],
        [0, 0, 2],
    ]
    maximum = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2],
        [2, 2, 2],
        [4, 3, 3],
    ]
    result = bankers_algorithm(available, maximum, allocation)
    return {
        "safe": result["safe"],
        "safe_sequence": " -> ".join(result["safe_sequence"]),
    }


def print_table(title, rows, columns):
    print(f"\n{title}")
    print("-" * len(title))
    headers = [header for header, _ in columns]
    widths = [
        max(len(header), *(len(str(row[key])) for row in rows))
        for header, key in columns
    ]
    print(" | ".join(header.ljust(width) for header, width in zip(headers, widths)))
    print("-+-".join("-" * width for width in widths))
    for row in rows:
        print(" | ".join(str(row[key]).ljust(width)
                         for (_, key), width in zip(columns, widths)))


def run_analysis():
    RESULTS_DIR.mkdir(exist_ok=True)

    cpu_rows = run_cpu_benchmark()
    memory_rows = run_memory_benchmark()
    disk_rows = run_disk_benchmark()
    deadlock_result = run_deadlock_demo()

    print_table("CPU SCHEDULING COMPARISON", cpu_rows, [
        ("Algorithm", "algorithm"),
        ("Avg WT", "average_waiting_time"),
        ("Avg TAT", "average_turnaround_time"),
    ])
    print_table("MEMORY ALLOCATION COMPARISON", memory_rows, [
        ("Algorithm", "algorithm"),
        ("Allocated", "allocated_processes"),
        ("Unallocated", "unallocated_processes"),
        ("Utilization %", "memory_utilization_percent"),
        ("Internal frag.", "internal_fragmentation"),
    ])
    print_table("DISK SCHEDULING COMPARISON", disk_rows, [
        ("Algorithm", "algorithm"),
        ("Total movement", "total_head_movement"),
        ("Average movement", "average_head_movement"),
    ])

    print("\nDEADLOCK SAFETY ANALYSIS")
    print("-----------------------")
    print("Safe state:", "Yes" if deadlock_result["safe"] else "No")
    print("Safe sequence:", deadlock_result["safe_sequence"] or "None")

    export_rows(RESULTS_DIR / "cpu_comparison.csv", cpu_rows)
    export_rows(RESULTS_DIR / "memory_comparison.csv", memory_rows)
    export_rows(RESULTS_DIR / "disk_comparison.csv", disk_rows)
    export_rows(RESULTS_DIR / "deadlock_analysis.csv", [deadlock_result])

    chart_paths = create_comparison_charts(
        RESULTS_DIR, cpu_rows, memory_rows, disk_rows
    )
    print("\nCSV reports saved in:", RESULTS_DIR)
    print("Charts generated:")
    for path in chart_paths:
        print(" -", path.name)

    return {
        "cpu": cpu_rows,
        "memory": memory_rows,
        "disk": disk_rows,
        "deadlock": deadlock_result,
    }


if __name__ == "__main__":
    run_analysis()
