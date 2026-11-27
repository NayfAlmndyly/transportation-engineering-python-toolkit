from numbers import Real
import math


def _validate_nonnegative_number(value, name):
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be a real number.")
    if not math.isfinite(float(value)) or value < 0:
        raise ValueError(f"{name} must be finite and non-negative.")


def summarize_volumes(counts, interval_minutes=15):
    """Summarize equal-duration traffic counts.

    Parameters
    ----------
    counts : sequence of numbers
        Traffic counts for consecutive, equal-duration intervals.
    interval_minutes : positive number
        Duration represented by each count.

    Returns
    -------
    dict
        Total volume, number of intervals, interval duration, average
        interval volume, peak interval volume, and peak interval (1-based).
    """
    values = list(counts)
    if not values:
        raise ValueError("counts must contain at least one value.")
    for value in values:
        _validate_nonnegative_number(value, "Each count")
    _validate_nonnegative_number(interval_minutes, "interval_minutes")
    if interval_minutes == 0:
        raise ValueError("interval_minutes must be greater than zero.")

    peak = max(values)
    return {
        "total_volume": sum(values),
        "number_of_intervals": len(values),
        "interval_minutes": interval_minutes,
        "average_interval_volume": sum(values) / len(values),
        "peak_interval_volume": peak,
        "peak_interval_number": values.index(peak) + 1,
    }


def calculate_phf(hourly_volume, peak_15min_volume):
    """Calculate the conventional 15-minute Peak Hour Factor.

    PHF = hourly_volume / (4 * peak_15min_volume).

    Inputs must describe the same peak hour; hourly_volume is the sum of
    its four 15-minute intervals and peak_15min_volume is the largest
    of those four intervals.
    """
    _validate_nonnegative_number(hourly_volume, "hourly_volume")
    _validate_nonnegative_number(peak_15min_volume, "peak_15min_volume")
    if peak_15min_volume == 0:
        if hourly_volume == 0:
            raise ValueError("PHF is undefined when both volumes are zero.")
        raise ValueError("peak_15min_volume cannot be zero when hourly volume is positive.")
    if hourly_volume == 0:
        raise ValueError("hourly_volume must be positive.")
    if peak_15min_volume > hourly_volume:
        raise ValueError("peak_15min_volume cannot exceed hourly_volume.")
    phf = hourly_volume / (4 * peak_15min_volume)
    if phf > 1:
        raise ValueError("Inputs are inconsistent: PHF cannot exceed 1.0.")
    return phf
