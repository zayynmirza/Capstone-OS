from pathlib import Path


def create_comparison_charts(output_dir, cpu_rows, memory_rows, disk_rows):
    """Generate labelled PNG comparison charts using Matplotlib."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    paths = []

    # CPU: average waiting and turnaround time.
    names = [row["algorithm"] for row in cpu_rows]
    waiting = [row["average_waiting_time"] for row in cpu_rows]
    turnaround = [row["average_turnaround_time"] for row in cpu_rows]
    x = list(range(len(names)))
    width = 0.36

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar([i - width / 2 for i in x], waiting, width, label="Average waiting time")
    ax.bar([i + width / 2 for i in x], turnaround, width, label="Average turnaround time")
    ax.set_title("CPU Scheduling Algorithm Comparison")
    ax.set_xlabel("Scheduling algorithm")
    ax.set_ylabel("Time units")
    ax.set_xticks(x, names)
    ax.legend()
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    path = output_dir / "cpu_comparison.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    paths.append(path)

    # Memory: utilization and allocation success.
    names = [row["algorithm"] for row in memory_rows]
    utilization = [row["memory_utilization_percent"] for row in memory_rows]
    allocated_percent = [
        row["allocated_processes"] / row["total_processes"] * 100
        for row in memory_rows
    ]

    fig, ax = plt.subplots(figsize=(8, 5))
    x = list(range(len(names)))
    ax.bar([i - width / 2 for i in x], utilization, width, label="Memory utilization (%)")
    ax.bar([i + width / 2 for i in x], allocated_percent, width, label="Processes allocated (%)")
    ax.set_title("Memory Allocation Algorithm Comparison")
    ax.set_xlabel("Allocation algorithm")
    ax.set_ylabel("Percentage (%)")
    ax.set_ylim(0, 110)
    ax.set_xticks(x, names)
    ax.legend()
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    path = output_dir / "memory_comparison.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    paths.append(path)

    # Disk: total head movement.
    names = [row["algorithm"] for row in disk_rows]
    movement = [row["total_head_movement"] for row in disk_rows]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(names, movement)
    ax.set_title("Disk Scheduling Algorithm Comparison")
    ax.set_xlabel("Disk scheduling algorithm")
    ax.set_ylabel("Total head movement (cylinders)")
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    path = output_dir / "disk_comparison.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    paths.append(path)

    return paths
