import matplotlib.pyplot as plt


def plot_interval_volumes(counts, interval_minutes=15, title="Traffic volume by interval"):
    """Plot traffic counts against interval start time in minutes."""
    values = list(counts)
    if not values:
        raise ValueError("counts must contain at least one value.")
    x = [i * interval_minutes for i in range(len(values))]
    fig, ax = plt.subplots()
    ax.bar(x, values, width=interval_minutes * 0.8)
    ax.set_xlabel("Minutes from start of observation")
    ax.set_ylabel("Vehicles")
    ax.set_title(title)
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    return fig, ax


def plot_speed_histogram(speeds, bins=10, title="Spot-speed distribution"):
    """Plot a histogram of spot-speed observations."""
    values = list(speeds)
    if not values:
        raise ValueError("speeds must contain at least one observation.")
    fig, ax = plt.subplots()
    ax.hist(values, bins=bins)
    ax.set_xlabel("Speed (use one consistent unit)")
    ax.set_ylabel("Frequency")
    ax.set_title(title)
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    return fig, ax
