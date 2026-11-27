from collections import deque


def _finalize(rows):
    """Calculate turnaround and waiting times from completion times."""
    for row in rows:
        row["turnaround_time"] = row["completion_time"] - row["arrival_time"]
        row["waiting_time"] = row["turnaround_time"] - row["burst_time"]

    count = len(rows)
    return {
        "processes": sorted(rows, key=lambda x: x["pid"]),
        "average_waiting_time": sum(x["waiting_time"] for x in rows) / count,
        "average_turnaround_time": sum(x["turnaround_time"] for x in rows) / count,
    }


def fcfs(processes):
    rows = [dict(p) for p in processes]
    time = 0
    gantt = []

    for p in sorted(rows, key=lambda x: (x["arrival_time"], x["pid"])):
        if time < p["arrival_time"]:
            gantt.append(("Idle", time, p["arrival_time"]))
            time = p["arrival_time"]
        start = time
        time += p["burst_time"]
        p["completion_time"] = time
        gantt.append((p["pid"], start, time))

    result = _finalize(rows)
    result["gantt"] = gantt
    return result


def sjf_non_preemptive(processes):
    pending = [dict(p) for p in processes]
    completed = []
    gantt = []
    time = 0

    while pending:
        ready = [p for p in pending if p["arrival_time"] <= time]
        if not ready:
            next_arrival = min(p["arrival_time"] for p in pending)
            gantt.append(("Idle", time, next_arrival))
            time = next_arrival
            continue

        chosen = min(ready, key=lambda p: (p["burst_time"], p["arrival_time"], p["pid"]))
        pending.remove(chosen)
        start = time
        time += chosen["burst_time"]
        chosen["completion_time"] = time
        completed.append(chosen)
        gantt.append((chosen["pid"], start, time))

    result = _finalize(completed)
    result["gantt"] = gantt
    return result


def priority_non_preemptive(processes):
    """Lower numeric priority value means higher priority."""
    pending = [dict(p) for p in processes]
    completed = []
    gantt = []
    time = 0

    while pending:
        ready = [p for p in pending if p["arrival_time"] <= time]
        if not ready:
            next_arrival = min(p["arrival_time"] for p in pending)
            gantt.append(("Idle", time, next_arrival))
            time = next_arrival
            continue

        chosen = min(ready, key=lambda p: (p["priority"], p["arrival_time"], p["pid"]))
        pending.remove(chosen)
        start = time
        time += chosen["burst_time"]
        chosen["completion_time"] = time
        completed.append(chosen)
        gantt.append((chosen["pid"], start, time))

    result = _finalize(completed)
    result["gantt"] = gantt
    return result


def round_robin(processes, quantum):
    if quantum <= 0:
        raise ValueError("Time quantum must be greater than zero.")

    pending = sorted((dict(p) for p in processes),
                     key=lambda p: (p["arrival_time"], p["pid"]))
    remaining = {p["pid"]: p["burst_time"] for p in pending}
    completion = {}
    ready = deque()
    time = 0
    index = 0
    gantt = []

    while len(completion) < len(pending):
        while index < len(pending) and pending[index]["arrival_time"] <= time:
            ready.append(pending[index]["pid"])
            index += 1

        if not ready:
            next_time = pending[index]["arrival_time"]
            if time < next_time:
                gantt.append(("Idle", time, next_time))
                time = next_time
            continue

        pid = ready.popleft()
        run_for = min(quantum, remaining[pid])
        start = time
        time += run_for
        remaining[pid] -= run_for
        gantt.append((pid, start, time))

        while index < len(pending) and pending[index]["arrival_time"] <= time:
            ready.append(pending[index]["pid"])
            index += 1

        if remaining[pid] > 0:
            ready.append(pid)
        else:
            completion[pid] = time

    rows = []
    for p in pending:
        row = dict(p)
        row["completion_time"] = completion[p["pid"]]
        rows.append(row)

    result = _finalize(rows)
    result["gantt"] = gantt
    return result


def _read_processes():
    n = int(input("Number of processes: "))
    if n <= 0:
        raise ValueError("Number of processes must be positive.")

    processes = []
    for i in range(n):
        print(f"\nProcess P{i + 1}")
        arrival = int(input("Arrival time: "))
        burst = int(input("Burst time: "))
        if arrival < 0 or burst <= 0:
            raise ValueError("Arrival time must be >= 0 and burst time > 0.")
        priority = int(input("Priority (smaller number = higher priority): "))
        processes.append({
            "pid": f"P{i + 1}",
            "arrival_time": arrival,
            "burst_time": burst,
            "priority": priority,
        })
    return processes


def _display(result):
    print("\nPID  AT  BT  CT  TAT  WT")
    print("-" * 30)
    for p in result["processes"]:
        print(f'{p["pid"]:>3}  {p["arrival_time"]:>2}  {p["burst_time"]:>2}  '
              f'{p["completion_time"]:>2}  {p["turnaround_time"]:>3}  {p["waiting_time"]:>2}')
    print(f'\nAverage waiting time: {result["average_waiting_time"]:.2f}')
    print(f'Average turnaround time: {result["average_turnaround_time"]:.2f}')
    print("Gantt chart:")
    print(" | ".join(f"{pid}({start}-{end})" for pid, start, end in result["gantt"]))


def run_cpu_menu():
    while True:
        print("\n--- CPU SCHEDULING ---")
        print("1. FCFS")
        print("2. SJF (Non-preemptive)")
        print("3. Priority (Non-preemptive)")
        print("4. Round Robin")
        print("5. Back")
        choice = input("Choice: ").strip()
        if choice == "5":
            return
        try:
            processes = _read_processes()
            if choice == "1":
                result = fcfs(processes)
            elif choice == "2":
                result = sjf_non_preemptive(processes)
            elif choice == "3":
                result = priority_non_preemptive(processes)
            elif choice == "4":
                quantum = int(input("Time quantum: "))
                result = round_robin(processes, quantum)
            else:
                print("Invalid choice.")
                continue
            _display(result)
        except (ValueError, KeyError) as exc:
            print(f"Input error: {exc}")
