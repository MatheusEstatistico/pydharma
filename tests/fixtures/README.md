# Fixtures

Reference values produced by `tools/r/make_fixtures.R`, two files per case:

- `<case>.csv.gz`: the simulation matrix, one row per observation and one column per simulation, without a header.
- `<case>.json`: everything else.

The schema below is a draft, to be settled in Phase 1 of the roadmap.

```json
{
  "case": "poisson_ok",
  "generated_with": {"R": "...", "DHARMa": "...", "MASS": "..."},
  "options": {"n": 250, "seed": 123, "method": "PIT", "integerResponse": true},
  "observed": [0.0],
  "fitted": [0.0],
  "residuals": [0.0],
  "tests": {
    "uniformity": {"statistic": 0.0, "p_value": 0.0},
    "dispersion": {"statistic": 0.0, "p_value": 0.0},
    "zero_inflation": {"statistic": 0.0, "p_value": 0.0},
    "outliers_binomial": {"statistic": 0, "p_value": 0.0},
    "outliers_bootstrap": {"statistic": 0, "p_value": 0.0, "n_boot": 1000}
  }
}
```

Keep each case to 200 observations or fewer. With 250 simulations, a continuous response then takes about 460 KB, and the pre-commit hook refuses files above 500 KB.

Do not edit these files by hand; regenerate them with the R script.
