import pytest
from modules.deadlock import bankers_algorithm, detect_deadlock, calculate_need

AVAILABLE = [3, 3, 2]
ALLOCATION = [
    [0, 1, 0],
    [2, 0, 0],
    [3, 0, 2],
    [2, 1, 1],
    [0, 0, 2],
]
MAXIMUM = [
    [7, 5, 3],
    [3, 2, 2],
    [9, 0, 2],
    [2, 2, 2],
    [4, 3, 3],
]


def test_bankers_finds_safe_state():
    result = bankers_algorithm(AVAILABLE, MAXIMUM, ALLOCATION)
    assert result["safe"] is True
    assert len(result["safe_sequence"]) == 5


def test_bankers_rejects_allocation_above_maximum():
    bad_max = [[0, 0, 0]]
    bad_alloc = [[1, 0, 0]]
    with pytest.raises(ValueError):
        bankers_algorithm([1, 1, 1], bad_max, bad_alloc)


def test_need_matrix_is_calculated():
    assert calculate_need([[3, 2]], [[1, 1]]) == [[2, 1]]


def test_detection_reports_deadlocked_process():
    result = detect_deadlock([0], [[1]], [[1]])
    assert result["deadlock"] is True
    assert result["processes"] == ["P0"]


def test_detection_reports_no_deadlock_when_request_can_be_met():
    result = detect_deadlock([1], [[1]], [[1]])
    assert result["deadlock"] is False


def test_bankers_rejects_mismatched_matrix_dimensions():
    with pytest.raises(ValueError):
        bankers_algorithm([1, 1], [[1]], [[1]])
