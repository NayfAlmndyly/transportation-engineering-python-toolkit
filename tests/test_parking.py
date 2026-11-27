import pytest
from te_toolkit import summarize_parking


def test_parking_summary():
    result = summarize_parking([10, 20, 30], 40)
    assert result["average_occupied_spaces"] == 20
    assert result["average_utilization_percent"] == 50


def test_parking_capacity_validation():
    with pytest.raises(ValueError):
        summarize_parking([41], 40)
