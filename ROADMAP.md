# Roadmap

The first release, v0.1.0, is planned in five phases. Each phase ends with a gate that must pass before the next one starts; two of the five gates compare output with DHARMa.

| Phase | Content | Gate |
| --- | --- | --- |
| 0 | Repository foundation | CI green, docs build |
| 1 | Residual core | For the same simulations, continuous residuals equal to `createDHARMa()` (tolerance 1e-12) and discrete residuals from R inside the computed intervals |
| 2 | statsmodels adapters | Under the right model, the uniformity test rejects at most 6.4% of 1,000 replicates per family |
| 3 | Statistical tests | Same statistics and p-values as DHARMa for the same simulations; bootstrap p-values within Monte Carlo error |
| 4 | Plots, documentation and release | Tutorials run in CI; v0.1.0 on PyPI |

## Phase 0: repository foundation

- [x] README, license, citation file, contributing guide, code of conduct, security policy and changelog.
- [x] `pyproject.toml` (hatchling), pre-commit, CI, documentation and release workflows.
- [x] Design notes in `docs/`.
- [ ] CI and Docs workflows green on GitHub after the first push.

## Phase 1: residual core

- [ ] `tools/r/make_fixtures.R`, run with DHARMa 0.5.1 or later and recording the R and package versions in every fixture.
- [ ] `create_residuals(simulated, observed, fitted=None, integer_response=False, method="pit", seed=None)`, with `simulated` of shape (n_obs, n_sim).
- [ ] Vectorized residuals: for each observation, the share of simulations below it and the share up to it, with a uniform draw between the two when they differ (see [quantile residuals](docs/theory/quantile-residuals.md)).
- [ ] `SimulationResiduals` object with the residuals, simulations, observed and fitted values, seed and `to_normal()`.
- [ ] Edge cases: observations outside all their simulations, missing values and a small number of simulations.
- [ ] Processing in blocks when the simulation matrix does not fit in memory.

## Phase 2: statsmodels adapters

- [ ] `simulate_residuals(results, n=250, seed=123)`, dispatched on the type of the results object.
- [ ] GLM families: Gaussian, Poisson, binomial (with any number of trials), gamma, inverse Gaussian and negative binomial with fixed alpha.
- [ ] Count models: Poisson, negative binomial (NB2 and NB-P), generalized Poisson and their zero-inflated versions.
- [ ] A fast sampler for the generalized Poisson models, because the one in statsmodels takes minutes.
- [ ] Integer responses recognized from the family, with an option to override.
- [ ] Offset, exposure and variance weights respected; clear errors for quasi-likelihood fits, frequency weights and families without a simulator (see [simulating from fitted models](docs/theory/simulation.md)).

## Phase 3: statistical tests

- [ ] `test_uniformity()`, with the p-value method that R would use for the same residuals.
- [ ] `test_generic(res, summary, alternative)`: compares an observed statistic with its simulated distribution.
- [ ] `test_dispersion()`, `test_zero_inflation()` and `test_outliers()` (binomial and bootstrap, with `margin`).
- [ ] Results as a dataclass with `statistic`, `p_value`, `alternative` and `method`, and a readable `repr`.
- [ ] Settle the open points listed in [tests and plots](docs/theory/tests-and-plots.md) with the fixtures.

## Phase 4: plots, documentation and release

- [ ] `plot_qq_uniform()`, showing the results of the uniformity, dispersion and outlier tests.
- [ ] `plot_residuals()` with quantile lines at 0.25, 0.5 and 0.75 and highlighted outliers.
- [ ] Tutorials: a missing quadratic term, overdispersed counts and excess zeros.
- [ ] Calibration study published as a notebook in the documentation.
- [ ] Final validation and release v0.1.0.

## After v0.1.0

- Mixed models: statsmodels `MixedLM`, conditional on the fitted random effects by default, and the variational Bayesian GLMMs.
- Bayesian models: posterior predictive simulations from Bambi and PyMC.
- `recalculate_residuals()` by group, which the temporal and spatial tests need when times or places repeat.
- Tests of quantiles, categorical predictors, temporal autocorrelation and spatial autocorrelation.
- Rotation of the residuals for models with correlated errors.
- Simultaneous confidence bands for the QQ plot, dispersion test with refitted models and parallel simulation.
