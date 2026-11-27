from te_toolkit import calculate_phf, summarize_volumes
from te_toolkit.plots import plot_interval_volumes
import matplotlib.pyplot as plt

# Four consecutive 15-minute counts for one hour.
counts = [120, 150, 180, 160]
summary = summarize_volumes(counts, interval_minutes=15)
phf = calculate_phf(hourly_volume=sum(counts), peak_15min_volume=max(counts))

print("Traffic volume summary:", summary)
print(f"Peak Hour Factor: {phf:.3f}")

plot_interval_volumes(counts)
plt.show()
