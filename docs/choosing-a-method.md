# Choosing a classification method

Start with two questions: what does the data look like, and what should the reader learn?

| Method | Good for | Watch out for |
|---|---|---|
| Equal interval | Even spread, familiar scales such as percentages | Empty classes with skewed data |
| Quantile | Ranking, balanced map colors | Similar values split, very different values grouped |
| Natural breaks | Clustered data with gaps | Breaks are specific to one dataset, so maps are hard to compare |
| Geometric progression | Positive, strongly right-skewed data | Cannot handle zero or negative values |
| Standard deviation | Showing distance from the mean | Harder to read, misleading with strong skew |

## Steps
1. Look at the histogram.
2. Check skewness, gaps and repeated values.
3. Compare two or three methods with the same class count.
4. Check class counts and GVF.
5. Map them and ask whether the pattern still makes sense.

## About GVF
GVF measures how much variation the classes explain. Natural breaks minimizes within-class
variation, so it will score at least as high as the others for the same class count.
A higher GVF alone does not make it the right choice.

## About the suggestion
The thresholds in `recommend()` are simple heuristics chosen for this project, not a standard.
