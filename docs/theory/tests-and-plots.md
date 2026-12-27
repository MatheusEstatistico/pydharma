# Tests and plots

Each test compares the observed data, or their residuals, with what the simulations show. The descriptions below follow the [reference manual of DHARMa 0.5.1](https://cran.r-project.org/web/packages/DHARMa/refman/DHARMa.html).

| Test | Statistic | p-value |
| --- | --- | --- |
| `test_uniformity()` | Kolmogorov–Smirnov distance between the residuals and U(0, 1) | one-sample KS test |
| `test_dispersion()` | variance of observed minus fitted, divided by the mean variance of simulated minus fitted | position of the observed variance among the simulated ones |
| `test_zero_inflation()` | observed zeros divided by the mean number of simulated zeros | position of the observed count among the simulated ones |
| `test_outliers()` | number of observations outside the range of their simulations | binomial or bootstrap |

`test_generic(res, summary)` is the engine behind the dispersion and zero-inflation tests: it applies `summary` to the observed data and to each simulated data set.

> [!WARNING]
> **Two points to settle with the fixtures.** The manual gives the statistic of `testGeneric()` as the ratio of observed to simulated, without saying how the simulations are averaged, and does not document the two-sided p-value. Start from the mean over simulations and from the usual Monte Carlo p-value below, then compare both with DHARMa output.

With $T$ the observed summary and $T_1, \dots, T_B$ the simulated ones:

```math
p = \min\left(1,\ 2 \min\left[\frac{1}{B} \sum_{b=1}^{B} \mathbf{1}(T_b \ge T),\ \frac{1}{B} \sum_{b=1}^{B} \mathbf{1}(T_b \le T)\right]\right)
```

## Uniformity

`scipy.stats.kstest` uses the exact distribution of the statistic by default. R's `ks.test`, which DHARMa calls, uses it only with fewer than 100 observations and no ties, and the asymptotic distribution otherwise. The distance is the same, but the p-values differ. To match DHARMa, pass `method="asymp"` when there are 100 or more observations or any ties, and `method="exact"` in the other cases.

## Dispersion

- A ratio above 1 points to overdispersion and a ratio below 1 to underdispersion.
- Fitted values must be on the scale of the response. For a binomial model with several trials, that is the expected number of successes.
- The analytical alternative, a chi-squared test on Pearson residuals, is not planned: the manual warns that it is biased towards underdispersion.
- [Leite, Rettelbach and Hartig (2025)](https://doi.org/10.32942/X23M14) (not read in full) compare dispersion tests for mixed models. Read it before adding mixed models in v0.2.

## Zero inflation

A ratio above 1 means more zeros than the fitted model expects. It does not show that a zero-inflated model is needed, because overdispersion or a missing predictor can produce the same pattern. The documentation should say so next to the function.

## Outliers

- An outlier is an observation outside the range of its simulations, on the lower side, the upper side or either (`margin`). It says nothing about how far outside, and outliers become rarer as the number of simulations grows.
- For a continuous response, each side has probability $1/(B + 1)$. With both sides, 1,000 observations and 250 simulations, about 8 outliers are expected.
- For integer responses this rate is not exact. DHARMa's binomial version then counts the residuals closer than $1/(B + 1)$ to 0 or 1, which is an approximation. The same rule is exact for continuous responses, because their grid step of $1/B$ is wider.
- By default, DHARMa uses the bootstrap for integer responses with up to 500 observations and the binomial test otherwise. This default is the only use of `integer_response` in pydharma.
- For the bootstrap, the manual recommends at least 1,000 simulations and 1,000 bootstrap replicates. DHARMa's own defaults are 250 and 100.

## Plots

- `plot_qq_uniform()` draws the residuals against uniform quantiles and shows the results of the uniformity, dispersion and outlier tests.
- `plot_residuals()` draws the residuals against the rank-transformed fitted values, or against a predictor, with quantile lines at 0.25, 0.5 and 0.75. Under the right model the lines are flat at those heights. Outliers are highlighted.

v0.1 fits the quantile lines with statsmodels `QuantReg` on B-splines, while DHARMa uses the qgam package. The lines will differ slightly, so plots are not part of the parity checks.
