def calculate_need(maximum, allocation):
    if len(maximum) != len(allocation):
        raise ValueError("Maximum and allocation matrices must have same row count.")
    return [
        [maximum[i][j] - allocation[i][j] for j in range(len(maximum[i]))]
        for i in range(len(maximum))
    ]


def bankers_algorithm(available, maximum, allocation):
    """Return whether the system is safe and, if so, a safe process sequence."""
    n = len(allocation)
    if n == 0 or len(maximum) != n:
        raise ValueError("Matrices must contain the same non-zero number of processes.")
    m = len(available)
    if any(len(row) != m for row in allocation + maximum):
        raise ValueError("Every matrix row must match the number of resource types.")
    if any(available[j] < 0 for j in range(m)):
        raise ValueError("Available resources cannot be negative.")

    need = calculate_need(maximum, allocation)
    if any(need[i][j] < 0 for i in range(n) for j in range(m)):
        raise ValueError("Allocation cannot exceed maximum demand.")

    work = available[:]
    finish = [False] * n
    safe_sequence = []

    while len(safe_sequence) < n:
        found = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                work = [work[j] + allocation[i][j] for j in range(m)]
                finish[i] = True
                safe_sequence.append(f"P{i}")
                found = True
        if not found:
            break

    return {
        "safe": all(finish),
        "safe_sequence": safe_sequence if all(finish) else [],
        "need": need,
    }


def detect_deadlock(available, allocation, request):
    """
    Detection algorithm for a current outstanding-request matrix.
    Processes able to finish are marked complete; unfinished processes
    at the end are reported as deadlocked.
    """
    n = len(allocation)
    m = len(available)
    if len(request) != n or any(len(row) != m for row in allocation + request):
        raise ValueError("Allocation and request matrices must match available resources.")
    if any(x < 0 for x in available):
        raise ValueError("Available resources cannot be negative.")

    work = available[:]
    finish = [not any(allocation[i]) for i in range(n)]

    changed = True
    while changed:
        changed = False
        for i in range(n):
            if not finish[i] and all(request[i][j] <= work[j] for j in range(m)):
                work = [work[j] + allocation[i][j] for j in range(m)]
                finish[i] = True
                changed = True

    deadlocked = [f"P{i}" for i in range(n) if not finish[i]]
    return {"deadlock": bool(deadlocked), "processes": deadlocked}


def _read_matrix(rows, cols, label):
    matrix = []
    print(f"Enter {label} matrix ({rows} rows, {cols} values per row):")
    for i in range(rows):
        values = [int(x) for x in input(f"Process P{i}: ").split()]
        if len(values) != cols:
            raise ValueError(f"Expected {cols} values in row {i}.")
        if any(x < 0 for x in values):
            raise ValueError("Resource values cannot be negative.")
        matrix.append(values)
    return matrix


def run_deadlock_menu():
    print("\n--- DEADLOCK MANAGEMENT ---")
    print("1. Banker's Algorithm (safety check)")
    print("2. Deadlock Detection")
    choice = input("Choice: ").strip()

    try:
        n = int(input("Number of processes: "))
        m = int(input("Number of resource types: "))
        if n <= 0 or m <= 0:
            raise ValueError("Counts must be positive.")

        available = [int(x) for x in input("Available resources: ").split()]
        if len(available) != m:
            raise ValueError(f"Enter exactly {m} available-resource values.")

        allocation = _read_matrix(n, m, "allocation")

        if choice == "1":
            maximum = _read_matrix(n, m, "maximum")
            result = bankers_algorithm(available, maximum, allocation)
            print("\nNeed matrix:")
            for i, row in enumerate(result["need"]):
                print(f"P{i}: {row}")
            if result["safe"]:
                print("System is in a SAFE state.")
                print("Safe sequence:", " -> ".join(result["safe_sequence"]))
            else:
                print("System is in an UNSAFE state. No safe sequence exists.")
        elif choice == "2":
            request = _read_matrix(n, m, "current outstanding request")
            result = detect_deadlock(available, allocation, request)
            if result["deadlock"]:
                print("Deadlock detected among:", ", ".join(result["processes"]))
            else:
                print("No deadlock detected.")
        else:
            print("Invalid choice.")
    except ValueError as exc:
        print(f"Input error: {exc}")
