import pytest

from modules.cpu_scheduling import (
    fcfs, sjf_non_preemptive, priority_non_preemptive, round_robin
)

SAMPLE = [
    {"pid": "P1", "arrival_time": 0, "burst_time": 5, "priority": 2},
    {"pid": "P2", "arrival_time": 1, "burst_time": 3, "priority": 1},
    {"pid": "P3", "arrival_time": 2, "burst_time": 1, "priority": 3},
]


@pytest.mark.parametrize("algorithm", [
    fcfs, sjf_non_preemptive, priority_non_preemptive
])
def test_non_preemptive_algorithms_complete_every_process(algorithm):
    result = algorithm(SAMPLE)
    assert len(result["processes"]) == 3
    assert all(p["completion_time"] >= p["arrival_time"] + p["burst_time"]
               for p in result["processes"])
    assert all(p["waiting_time"] >= 0 for p in result["processes"])


def test_fcfs_known_completion_times():
    result = fcfs(SAMPLE)
    by_pid = {p["pid"]: p for p in result["processes"]}
    assert by_pid["P1"]["completion_time"] == 5
    assert by_pid["P2"]["completion_time"] == 8
    assert by_pid["P3"]["completion_time"] == 9


def test_sjf_uses_shortest_ready_process():
    result = sjf_non_preemptive(SAMPLE)
    assert result["gantt"][0][0] == "P1"
    assert result["gantt"][1][0] == "P3"


def test_round_robin_completes_all_processes():
    result = round_robin(SAMPLE, 2)
    assert len(result["processes"]) == 3
    assert all(p["completion_time"] > 0 for p in result["processes"])


@pytest.mark.parametrize("quantum", [0, -1])
def test_round_robin_rejects_invalid_quantum(quantum):
    with pytest.raises(ValueError):
        round_robin(SAMPLE, quantum)


def test_cpu_handles_idle_time_before_first_arrival():
    processes = [{"pid": "P1", "arrival_time": 4, "burst_time": 2, "priority": 1}]
    result = fcfs(processes)
    assert result["gantt"][0] == ("Idle", 0, 4)
    assert result["processes"][0]["completion_time"] == 6
