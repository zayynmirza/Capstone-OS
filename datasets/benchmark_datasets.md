# Benchmark Datasets

Use the same dataset for every algorithm within the same module.

## CPU scheduling

| PID | Arrival time | Burst time | Priority |
|---|---:|---:|---:|
| P1 | 0 | 7 | 3 |
| P2 | 2 | 4 | 1 |
| P3 | 4 | 1 | 4 |
| P4 | 5 | 4 | 2 |
| P5 | 6 | 6 | 5 |

Round Robin quantum: 2 time units. Smaller priority number means higher priority.

## Memory allocation

- Blocks: 100, 500, 200, 300, 600
- Processes: 212, 417, 112, 426

## Disk scheduling

- Initial head: 50
- Requests: 82, 170, 43, 140, 24, 16, 190
- Cylinders: 0 through 199
- SCAN/C-SCAN initial direction: right

## Deadlock safety example

Available: [3, 3, 2]

Allocation:
```text
0 1 0
2 0 0
3 0 2
2 1 1
0 0 2
```

Maximum:
```text
7 5 3
3 2 2
9 0 2
2 2 2
4 3 3
```
