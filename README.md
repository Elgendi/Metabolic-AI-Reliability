# Metabolic AI reliability

Why can referrals increase by 50% even when AUROC stays the same? This example doubles predicted odds without changing anyone’s rank. At a 20% threshold, the extra 200 referrals include 28 true positives and 172 false positives.

![Overlapping ROC curves, diverging calibration curves and threshold-dependent net benefit](figures/worked_example.png)

## Reproduce the example

Run these commands from the repository root with Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python example/reproduce.py
```

Python constructs the cohort from nine event counts. No download, random seed or trained model is needed. Running the script replaces the CSV, JSON, LaTeX table and environment report in [example](example/), and regenerates the [PDF](figures/worked_example.pdf) and PNG in [figures](figures/).

## Check the results in R

With base R installed, run the following from the repository root. This optional check reads the supplied CSV, so it can run without Python.

```sh
Rscript example/verify.R
```

The R check uses average ranks for AUROC and compares both columns against all seven published-precision values below. It checks the existing data rather than generating a second cohort. The R check has not yet been run by the package preparer.

| Measure | Baseline | Shifted |
|---|---:|---:|
| AUROC | 0.7771 | 0.7771 |
| Mean predicted risk | 0.2222 | 0.3327 |
| Brier score | 0.1428 | 0.1576 |
| Referrals | 400 | 600 |
| True positives | 156 | 184 |
| False positives | 244 | 416 |
| Net benefit | 0.1056 | 0.0889 |

## Data and interpretation

All [900 records](example/records.csv) are synthetic. Each synthetic_id identifies one row. The stratum identifies one of nine groups of 100. The binary outcome equals 1 for an event. Each group's baseline_probability equals its event proportion. The shifted_probability is 2p/(1+p), where p is the baseline probability. The figure labels the shifted predictions “Biased”.

Scores at or above 0.20 trigger referral. At this threshold, each false positive carries a weight of 0.25. The change in net benefit is (28 − 172 × 0.25)/900, equivalent to 16.7 fewer true-positive equivalents per 1,000 individuals. These are teaching data and provide no estimate of clinical performance.

See [numerical results](example/metrics.json), [LaTeX table](example/results_rows.tex) and [software versions](example/environment.txt).

## Related manuscript

Amar Ahmad, Mohamed Elgendi, Youssef Idaghdour and Fatme Al Anouti. *Statistical limits and reliability of artificial intelligence in metabolic health prediction: A tutorial review*. Section 18.1, Table 1 and Box 1.
