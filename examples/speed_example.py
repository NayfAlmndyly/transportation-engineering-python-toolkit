from te_toolkit import summarize_speeds
from te_toolkit.plots import plot_speed_histogram
import matplotlib.pyplot as plt

# Illustrative spot speeds in km/h. Use a consistent unit in each dataset.
speeds = [42, 45, 47, 51, 53, 48, 56, 59, 44, 50, 52, 61]
print(summarize_speeds(speeds))

plot_speed_histogram(speeds)
plt.show()
