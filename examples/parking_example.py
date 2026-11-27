from te_toolkit import summarize_parking

# Occupied spaces observed every 15 minutes in a 40-space parking area.
observations = [18, 22, 27, 30, 28, 24, 20]
print(summarize_parking(observations, total_spaces=40))
