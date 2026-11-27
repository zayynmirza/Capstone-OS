import pytest
from modules.disk_scheduling import fcfs, sstf, scan, c_scan


REQUESTS = [82, 170, 43, 140, 24, 16, 190]
HEAD = 50


def test_fcfs_known_total_movement():
    result = fcfs(REQUESTS, HEAD)
    assert result["total_head_movement"] == 642


def test_sstf_known_total_movement():
    result = sstf(REQUESTS, HEAD)
    assert result["total_head_movement"] == 208


def test_scan_known_total_movement():
    result = scan(REQUESTS, HEAD, 200, "right")
    assert result["total_head_movement"] == 332


def test_cscan_known_total_movement():
    result = c_scan(REQUESTS, HEAD, 200, "right")
    assert result["total_head_movement"] == 391


@pytest.mark.parametrize("head", [-1, 200])
def test_scan_rejects_out_of_range_head(head):
    with pytest.raises(ValueError):
        scan(REQUESTS, head, 200)


def test_cscan_rejects_out_of_range_request():
    with pytest.raises(ValueError):
        c_scan([10, 200], 50, 200)


def test_scan_rejects_invalid_direction():
    with pytest.raises(ValueError):
        scan(REQUESTS, HEAD, 200, "up")
