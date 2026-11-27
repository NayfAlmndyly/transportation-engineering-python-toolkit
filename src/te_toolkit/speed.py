import math
import numpy as np


def summarize_speeds(speeds, percentiles=(15, 50, 85, 95)):
    """Return descriptive statistics for spot-speed observations.

    All speeds must use the same unit. Percentiles use NumPy's default
    linear interpolation method.
    """
    values = np.asarray(list(speeds), dtype=float)
    if values.size == 0:
        raise ValueError("speeds must contain at least one observation.")
    if not np.all(np.isfinite(values)):
        raise ValueError("Speeds must be finite numbers.")
    if np.any(values < 0):
        raise ValueError("Speeds must be non-negative.")

    requested = tuple(percentiles)
    for p in requested:
        if isinstance(p, bool) or not isinstance(p, (int, float)) or not 0 <= p <= 100:
            raise ValueError("Each percentile must be between 0 and 100.")

    result = {
        "count": int(values.size),
        "mean": float(np.mean(values)),
        "median": float(np.median(values)),
        "sample_standard_deviation": float(np.std(values, ddof=1)) if values.size > 1 else 0.0,
        "minimum": float(np.min(values)),
        "maximum": float(np.max(values)),
        "percentiles": {
            f"p{p:g}": float(np.percentile(values, p)) for p in requested
        },
    }
    return result
