# Validation plan

v0.1.0 ships only when two checks pass: parity with DHARMa on the same simulations, and test sizes close to the nominal level in a simulation study.

## Reference version

Fixtures use DHARMa 0.5.1 or later. In earlier versions, `testDispersion()` was biased for binomial models with more than one trial, because it subtracted fitted proportions from numbers of successes ([release notes](https://cran.r-project.org/web/packages/DHARMa/news/news.html)). Fixtures made with 0.5.0 would turn that error into a reference value.

## Parity with DHARMa

The parity tests load the simulation matrix, the observed response and the fitted values saved by R, and pass them to `create_residuals()`. The two languages never have to fit the same model or share a random number generator.

| Quantity | Check |
| --- | --- |
| Residuals, continuous response | equal, tolerance 1e-12 |
| Residuals, discrete response | the residual from R lies inside the interval computed in Python |
| KS distance, dispersion ratio, zero ratio, outlier count | equal for the residuals and simulations from R, tolerance 1e-12 |
| p-values without resampling | equal, tolerance 1e-6 |
| Bootstrap p-value of the outlier test | within 2 Monte Carlo standard errors |

If a discrete residual from R falls outside its interval, DHARMa's definition differs from the one in [quantile residuals](theory/quantile-residuals.md), and the difference must be documented.

### Cases

| Case | Fit in R | What it exercises |
| --- | --- | --- |
| `gaussian_ok` | `glm(family = gaussian)` | continuous response, exact parity |
| `poisson_ok` | `glm(family = poisson)` | random draw on ties |
| `poisson_quadratic` | Poisson without the quadratic term | pattern along a predictor |
| `poisson_overdispersed` | Poisson on overdispersed counts | dispersion ratio above 1 |
| `poisson_zeros` | Poisson on counts with 20% extra zeros | zero ratio above 1 |
| `binomial_1`, `binomial_10` | `glm(family = binomial)`, 1 and 10 trials | response and fitted values on the count scale |
| `negbin_ok` | `MASS::glm.nb()` | negative binomial |

## Calibration study

The study follows the ADEMP structure of [Morris, White and Crowther (2019)](https://doi.org/10.1002/sim.8086). Write the protocol before running it.

| Element | Definition |
| --- | --- |
| Aims | size and power of the uniformity, dispersion, zero-inflation and outlier tests |
| Data-generating mechanisms | Poisson, binomial (1 and 10 trials) and negative binomial; 50, 200 and 1,000 observations; right model, missing quadratic term, overdispersion and 20% extra zeros |
| Estimand | rejection rate at the 5% level |
| Methods | the four tests, with 100, 250 and 1,000 simulations per fit |
| Performance | rejection rate with its Monte Carlo standard error, from 1,000 replicates per cell |

The Monte Carlo standard error of a rejection rate $p$ over $R$ replicates is

```math
\sqrt{\frac{p (1 - p)}{R}},
```

which is about 0.7 percentage points for $p = 0.05$ and $R = 1000$.

- Under the right model, the rejection rate should be at most 6.4% (5% plus 2 standard errors). A test with a true size of 5% still exceeds this limit in about 2% of the cells, or roughly 3 of the 144 in this design. Rerun such cells with a new seed and 10,000 replicates before treating them as errors.
- Rates below 5% are expected in some cells, because the parameters are estimated. Report them.
- Run a subset of the cells in R with DHARMa and compare the rates.

## Automated tests

- Property-based tests (hypothesis): residuals lie between 0 and 1, repeat with the same seed and do not depend on the order of the simulations.
- Regression tests against the R fixtures.
- Smoke tests for the plots.
