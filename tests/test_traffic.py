import pytest
from te_toolkit import calculate_phf, summarize_volumes


def test_volume_summary():
    result = summarize_volumes([120, 150, 180, 160])
    assert result["total_volume"] == 610
    assert result["peak_interval_volume"] == 180
    assert result["peak_interval_number"] == 3


def test_phf():
    assert calculate_phf(610, 180) == pytest.approx(610 / 720)


def test_phf_rejects_inconsistent_values():
    with pytest.raises(ValueError):
        calculate_phf(100, 110)


def test_empty_counts_rejected():
    with pytest.raises(ValueError):
        summarize_volumes([])
