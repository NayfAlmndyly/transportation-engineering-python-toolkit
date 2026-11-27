from numbers import Real
import math


def summarize_parking(occupied_counts, total_spaces):
    """Summarize parking occupancy observations.

    `occupied_counts` must contain the number of occupied spaces at each
    observation time. Observations should be taken at consistent intervals
    if the average is intended to represent a time average.
    """
    if isinstance(total_spaces, bool) or not isinstance(total_spaces, Real):
        raise TypeError("total_spaces must be a real number.")
    if not math.isfinite(float(total_spaces)) or total_spaces <= 0:
        raise ValueError("total_spaces must be finite and greater than zero.")

    counts = list(occupied_counts)
    if not counts:
        raise ValueError("occupied_counts must contain at least one observation.")
    for count in counts:
        if isinstance(count, bool) or not isinstance(count, Real):
            raise TypeError("Each occupied count must be a real number.")
        if not math.isfinite(float(count)) or count < 0:
            raise ValueError("Occupied counts must be finite and non-negative.")
        if count > total_spaces:
            raise ValueError("An occupied count cannot exceed total_spaces.")

    average_occupied = sum(counts) / len(counts)
    return {
        "number_of_observations": len(counts),
        "total_spaces": total_spaces,
        "average_occupied_spaces": average_occupied,
        "maximum_occupied_spaces": max(counts),
        "average_utilization_percent": average_occupied / total_spaces * 100,
        "maximum_utilization_percent": max(counts) / total_spaces * 100,
    }
