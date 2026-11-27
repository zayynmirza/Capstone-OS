def allocate_memory(blocks, processes, strategy):
    """
    Allocate each process to a memory block.
    A block can hold one process in this basic contiguous-allocation model.
    """
    available = list(blocks)
    allocations = []
    total_allocated = 0

    for index, size in enumerate(processes, start=1):
        candidates = [(i, block) for i, block in enumerate(available) if block >= size]

        if not candidates:
            allocations.append({
                "process": f"P{index}", "size": size,
                "block": None, "fragmentation": None
            })
            continue

        if strategy == "first":
            chosen_index, block_size = candidates[0]
        elif strategy == "best":
            chosen_index, block_size = min(candidates, key=lambda item: item[1])
        elif strategy == "worst":
            chosen_index, block_size = max(candidates, key=lambda item: item[1])
        else:
            raise ValueError("Strategy must be first, best, or worst.")

        available[chosen_index] = -1  # Mark block as occupied.
        internal_fragmentation = block_size - size
        total_allocated += size
        allocations.append({
            "process": f"P{index}",
            "size": size,
            "block": block_size,
            "fragmentation": internal_fragmentation,
        })

    total_memory = sum(blocks)
    utilization = (total_allocated / total_memory * 100) if total_memory else 0
    return {
        "allocations": allocations,
        "total_memory": total_memory,
        "memory_used_by_processes": total_allocated,
        "utilization_percent": utilization,
        "unallocated_processes": sum(x["block"] is None for x in allocations),
    }


def run_memory_menu():
    print("\n--- MEMORY MANAGEMENT ---")
    try:
        blocks = [int(x) for x in input("Enter memory block sizes (space-separated): ").split()]
        processes = [int(x) for x in input("Enter process sizes (space-separated): ").split()]
        if not blocks or not processes or any(x <= 0 for x in blocks + processes):
            raise ValueError("Enter non-empty lists containing positive sizes only.")

        print("\n1. First Fit\n2. Best Fit\n3. Worst Fit")
        choice = input("Choice: ").strip()
        strategy = {"1": "first", "2": "best", "3": "worst"}.get(choice)
        if strategy is None:
            print("Invalid choice.")
            return

        result = allocate_memory(blocks, processes, strategy)
        print("\nProcess  Size  Allocated block  Internal fragmentation")
        for item in result["allocations"]:
            block = item["block"] if item["block"] is not None else "Not allocated"
            frag = item["fragmentation"] if item["fragmentation"] is not None else "-"
            print(f'{item["process"]:>7}  {item["size"]:>4}  {str(block):>15}  {str(frag):>22}')
        print(f'\nMemory utilization: {result["utilization_percent"]:.2f}%')
        print(f'Unallocated processes: {result["unallocated_processes"]}')
    except ValueError as exc:
        print(f"Input error: {exc}")
