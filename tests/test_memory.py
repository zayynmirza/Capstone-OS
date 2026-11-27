import pytest
from modules.memory_management import allocate_memory


@pytest.mark.parametrize("strategy", ["first", "best", "worst"])
def test_memory_algorithms_return_one_result_per_process(strategy):
    result = allocate_memory([100, 500, 200], [90, 150, 600], strategy)
    assert len(result["allocations"]) == 3
    assert result["unallocated_processes"] >= 1


def test_best_fit_allocates_smallest_suitable_block():
    result = allocate_memory([100, 500, 200], [180], "best")
    assert result["allocations"][0]["block"] == 200
    assert result["allocations"][0]["fragmentation"] == 20


def test_process_larger_than_every_block_is_not_allocated():
    result = allocate_memory([50, 100], [101], "first")
    assert result["allocations"][0]["block"] is None
    assert result["unallocated_processes"] == 1


def test_unknown_memory_strategy_is_rejected():
    with pytest.raises(ValueError):
        allocate_memory([100], [20], "unknown")


def test_zero_total_memory_utilization_is_safe():
    result = allocate_memory([10], [10], "first")
    assert result["utilization_percent"] == 100
