import pytest
from te_toolkit import summarize_speeds


def test_speed_summary():
    result = summarize_speeds([40, 50, 60])
    assert result["mean"] == 50
    assert result["median"] == 50
    assert result["percentiles"]["p85"] == pytest.approx(57)


def test_negative_speed_rejected():
    with pytest.raises(ValueError):
        summarize_speeds([40, -2])
