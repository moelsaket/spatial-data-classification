# Spatial Data Classification

Understand your data, then choose a classification method for your map.

[العربية](README.ar.md)

> Early-stage, independent community project. Not affiliated with or endorsed by any GIS vendor.

## Features
- Equal interval, quantile, natural breaks (Fisher-Jenks), geometric progression, standard deviation
- Data summary: skewness, gaps, dominant values
- Method comparison with class counts and Goodness of Variance Fit (GVF)
- A rule-of-thumb suggestion with its reason
- Pure Python (3.9+), no dependencies

## Quick start
Run from the repository folder:

```bash
python -m gisclassify examples/sample.csv population -k 5
```

```python
from gisclassify import natural_breaks, gvf

values = [6, 15, 30, 66, 105]
breaks = natural_breaks(values, 3)   # upper bound of each class
print(breaks, gvf(values, breaks))
```

## Choosing a method
See the [method guide](docs/choosing-a-method.md). The sample data is made up for demonstration.

## Tests
```bash
python -m unittest discover -s tests
```

## Roadmap
- Histogram with class breaks
- Head/tail breaks and logarithmic classification
- Notebooks and classroom exercises
- GeoJSON input

## License
MIT
