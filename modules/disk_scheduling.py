def _movement(sequence, start):
    head = start
    total = 0
    movements = []
    for request in sequence:
        distance = abs(request - head)
        movements.append(distance)
        total += distance
        head = request
    return {
        "sequence": sequence,
        "movements": movements,
        "total_head_movement": total,
        "average_head_movement": total / len(sequence) if sequence else 0,
    }


def fcfs(requests, head):
    return _movement(list(requests), head)


def sstf(requests, head):
    pending = list(requests)
    sequence = []
    current = head
    while pending:
        chosen = min(pending, key=lambda x: (abs(x - current), x))
        pending.remove(chosen)
        sequence.append(chosen)
        current = chosen
    return _movement(sequence, head)


def scan(requests, head, disk_size, direction="right"):
    if not 0 <= head < disk_size:
        raise ValueError("Head position must be within disk bounds.")
    if any(not 0 <= r < disk_size for r in requests):
        raise ValueError("All requests must be within disk bounds.")
    if direction not in ("left", "right"):
        raise ValueError("Direction must be left or right.")

    left = sorted([r for r in requests if r < head])
    right = sorted([r for r in requests if r >= head])
    sequence = []

    if direction == "right":
        sequence.extend(right)
        if head != disk_size - 1:
            sequence.append(disk_size - 1)
        sequence.extend(reversed(left))
    else:
        sequence.extend(reversed(left))
        if head != 0:
            sequence.append(0)
        sequence.extend(right)

    return _movement(sequence, head)


def c_scan(requests, head, disk_size, direction="right"):
    if not 0 <= head < disk_size:
        raise ValueError("Head position must be within disk bounds.")
    if any(not 0 <= r < disk_size for r in requests):
        raise ValueError("All requests must be within disk bounds.")
    if direction not in ("left", "right"):
        raise ValueError("Direction must be left or right.")

    left = sorted([r for r in requests if r < head])
    right = sorted([r for r in requests if r >= head])
    sequence = []

    if direction == "right":
        sequence.extend(right)
        if left:
            sequence.extend([disk_size - 1, 0])
            sequence.extend(left)
    else:
        sequence.extend(reversed(left))
        if right:
            sequence.extend([0, disk_size - 1])
            sequence.extend(reversed(right))

    return _movement(sequence, head)


def run_disk_menu():
    print("\n--- DISK SCHEDULING ---")
    try:
        requests = [int(x) for x in input("Enter disk requests (space-separated): ").split()]
        if not requests:
            raise ValueError("Request queue cannot be empty.")
        head = int(input("Initial head position: "))
        print("\n1. FCFS\n2. SSTF\n3. SCAN\n4. C-SCAN")
        choice = input("Choice: ").strip()

        if choice == "1":
            result = fcfs(requests, head)
        elif choice == "2":
            result = sstf(requests, head)
        elif choice in ("3", "4"):
            disk_size = int(input("Disk size (number of cylinders): "))
            direction = input("Direction (left/right): ").strip().lower()
            if choice == "3":
                result = scan(requests, head, disk_size, direction)
            else:
                result = c_scan(requests, head, disk_size, direction)
        else:
            print("Invalid choice.")
            return

        print("\nService sequence:", " -> ".join(map(str, result["sequence"])))
        print("Head movements:", result["movements"])
        print("Total head movement:", result["total_head_movement"])
        print(f'Average head movement: {result["average_head_movement"]:.2f}')
    except ValueError as exc:
        print(f"Input error: {exc}")
