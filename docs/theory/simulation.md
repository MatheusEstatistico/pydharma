# Simulating from fitted models

`simulate_residuals()` needs one thing from a fitted model: a matrix of simulated responses, with one row per observation and one column per simulation. In v0.1 the parameters stay at their estimates.

## statsmodels models in v0.1

`results.get_distribution()` returns a frozen distribution with SciPy's interface and one element per observation. This was checked with statsmodels 0.14.4 and 0.15.0. The generalized Poisson and zero-inflated distributions belong to statsmodels; the others are SciPy's.

| Model | Distribution |
| --- | --- |
| `GLM`, Gaussian | `norm` |
| `GLM`, Poisson | `poisson` |
| `GLM`, binomial | `binom` |
| `GLM`, gamma | `gamma` |
| `GLM`, inverse Gaussian | `invgauss` |
| `GLM`, negative binomial (alpha fixed by the user) | `nbinom` |
| `Poisson` | `poisson` |
| `NegativeBinomial` (NB2), `NegativeBinomialP` | `nbinom` |
| `GeneralizedPoisson` | `genpoisson_p` |
| `ZeroInflatedPoisson` | `zipoisson` |
| `ZeroInflatedNegativeBinomialP` | `zinegbin` |
| `ZeroInflatedGeneralizedPoisson` | `zigenpoisson` |

Offset and exposure are applied by default when the method is called without new data.

## Cases that give wrong residuals without an error

- **Binomial with several trials.** statsmodels stores the response as a proportion, and `get_distribution()` assumes a single trial. Pass `n_trials=model.n_trials` to simulate counts, and multiply the response and the fitted values by `n_trials`, so that all three are on the count scale.
- **Variance weights.** `get_distribution()` uses `var_weights=1.0` unless told otherwise. Pass `model.var_weights`.
- **Quasi-likelihood fits.** A Poisson GLM fitted with `scale="X2"` still returns a plain Poisson distribution, without the estimated dispersion. The adapter raises an error when a Poisson, binomial or negative binomial fit has a scale other than 1.
- **Frequency weights.** A row with `freq_weights` above 1 stands for several observations but gets a single simulated value. The adapter raises an error that asks the user to expand the rows.

Tweedie models have no `get_distribution()`. The adapter raises an error that points to `create_residuals()`.

## Sampling

- Draw with `rvs(size=(n_sim, n_obs), random_state=rng)` and transpose, where `rng` is a `numpy.random.Generator` created from `seed`.
- The default is `n=250` and `seed=123`, as in DHARMa, so that the same code gives the same residuals.
- Generalized Poisson models need their own sampler. In a test with statsmodels 0.15.0, 250 simulations of 1,000 observations through `rvs()` took about 45 seconds for `genpoisson_p` and more than 5 minutes for `zigenpoisson`; every other model tested took less than a second. Draw the structural zeros separately, and invert a tabulated distribution function for each observation.
- A matrix of 100,000 observations by 1,000 simulations takes 800 MB in double precision. The core works in blocks and keeps only the counts below and equal to each observation, plus the summaries that the tests need.

## Random effects (v0.2)

A simulation can keep the fitted random effects (conditional) or draw new ones (unconditional). Since version 0.5.0, DHARMa conditions on all fitted random effects by default. Its manual explains that drawing new ones tests the model as a whole, but adds variability and correlation that can hide other problems and, in some cases, inflate the type I error. pydharma will use the same default.

## Bayesian models (v0.2)

Posterior predictive draws already form the matrix, so they go straight to `create_residuals()`. In Bambi, `Model.predict()` with `kind="response"` returns them. For the fitted values, the DHARMa manual recommends the median of the posterior predictions.

The same data serve to fit and to check the model, so these residuals tend to look better than they should ([Feng, Li and Sadeghpour 2020](https://doi.org/10.1186/s12874-020-01055-2)).
