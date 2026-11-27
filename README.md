# Transportation Engineering Python Toolkit

A beginner-friendly, open-source Python toolkit for common transportation-engineering data tasks.

## Current features

- **Traffic volume analysis:** summarize interval counts and identify the peak interval.
- **Peak Hour Factor (PHF):** calculate PHF from hourly volume and the highest 15-minute volume.
- **Parking analysis:** summarize occupancy, utilization, and turnover from observation data.
- **Spot-speed analysis:** calculate descriptive statistics and percentile speeds.
- **Visualization:** create simple charts for traffic counts and spot-speed observations.

> Status: initial academic project. Validate calculations and assumptions against your course requirements and the applicable local standards before using results in engineering decisions.

## Installation

Python 3.9 or newer is recommended.

```bash
git clone https://github.com/NayfAlmndyly/transportation-engineering-python-toolkit.git
cd transportation-engineering-python-toolkit
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install the package:

```bash
pip install -e ".[dev]"
```

## Quick start

```python
from te_toolkit import calculate_phf, summarize_volumes

counts = [120, 150, 180, 160]  # four consecutive 15-minute counts
summary = summarize_volumes(counts, interval_minutes=15)
phf = calculate_phf(hourly_volume=sum(counts), peak_15min_volume=max(counts))

print(summary)
print(f"PHF: {phf:.3f}")
```

For a 60-minute hour divided into four 15-minute intervals:

\[
PHF = \frac{V}{4 \times V_{15}}
\]

where `V` is the total hourly volume and `V15` is the highest 15-minute volume.

## Input formats

### Traffic counts

Provide a sequence of non-negative counts with equal interval lengths.

### Parking observations

Provide a list of occupied-space counts recorded at regular observation times, plus the total number of parking spaces. The initial implementation reports average occupancy and utilization. It does not estimate turnover unless vehicle arrival/departure or unique-vehicle data are supplied.

### Spot speeds

Provide observed vehicle speeds in one consistent unit (for example, km/h). The toolkit reports mean, median, standard deviation, and selected percentiles.

## Example scripts

Run the examples from the repository root:

```bash
python examples/traffic_volume_example.py
python examples/parking_example.py
python examples/speed_example.py
```

## Tests

```bash
pytest
```

## Project structure

```text
src/te_toolkit/       Reusable calculation functions
examples/             Small, reproducible examples
tests/                Automated tests
```

## Roadmap

- Add CSV/Excel import and validation.
- Add turning-movement and intersection analysis helpers.
- Add parking turnover when vehicle-level observations are available.
- Add unit-aware inputs and more validation.
- Add documentation and examples based on verified course references.

## Contributing

Issues and pull requests are welcome. Please include:
1. A clear description of the proposed change.
2. A small example dataset where relevant.
3. Tests for new calculations.
4. References or assumptions for engineering formulas.

## Disclaimer

This project is an educational software tool, not a substitute for professional engineering judgment, field verification, or applicable design standards. Check units, data quality, and formula assumptions before relying on outputs.
