# From DHARMa to pydharma

Planned Python counterparts of the main DHARMa functions. Names may change before v0.1.0.

| DHARMa (R) | pydharma (planned) | Version |
| --- | --- | --- |
| `simulateResiduals()` | `simulate_residuals()` | v0.1 |
| `createDHARMa()` | `create_residuals()` | v0.1 |
| `residuals(x, quantileFunction = qnorm)` | `SimulationResiduals.to_normal()` | v0.1 |
| `testUniformity()` | `test_uniformity()` | v0.1 |
| `testDispersion()` | `test_dispersion()` | v0.1 |
| `testZeroInflation()` | `test_zero_inflation()` | v0.1 |
| `testOutliers()` | `test_outliers()` | v0.1 |
| `testGeneric()` | `test_generic()` | v0.1 |
| `plotQQunif()` | `plot_qq_uniform()` | v0.1 |
| `plotResiduals()` | `plot_residuals()` | v0.1 |
| `createData()` | example-data generator in `pydharma.data` | v0.1 |
| `plot()`, `testResiduals()` | call the individual plots and tests; a combined view may come later | |
| `recalculateResiduals()` | `recalculate_residuals()` | v0.2 |
| `testQuantiles()` | `test_quantiles()` | v0.2 |
| `testCategorical()` | `test_categorical()` | v0.2 |
| `testTemporalAutocorrelation()` | `test_temporal_autocorrelation()` | v0.2 |
| `testSpatialAutocorrelation()` | `test_spatial_autocorrelation()` | v0.2 |
| `testPhylogeneticAutocorrelation()`, `simulateLRT()` | not planned | |

## Deliberate differences

- **Random numbers.** NumPy and R draw different numbers from the same seed, so residuals of discrete responses match in distribution, not value by value.
- **Plots on request.** Tests return a result and never draw. In DHARMa, most tests plot by default.
- **Fitted values on the response scale.** `create_residuals()` expects counts, not proportions, for binomial models with several trials.
