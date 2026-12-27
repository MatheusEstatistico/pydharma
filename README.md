# pydharma

**Simulation-based residual diagnostics for generalized linear models in Python, validated against the R package DHARMa.**

[![CI](https://github.com/MatheusEstatistico/pydharma/actions/workflows/ci.yml/badge.svg)](https://github.com/MatheusEstatistico/pydharma/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Status: pre-alpha](https://img.shields.io/badge/status-pre--alpha-lightgrey.svg)

> **Status: pre-alpha.** This repository holds the documentation and project scaffolding only; no code has been released yet. The first release, v0.1.0, is planned in [ROADMAP.md](ROADMAP.md).

## Why

Pearson and deviance residuals of count and binary models show bands and funnels even when the model is right, so they are hard to judge by eye. Simulation-based quantile residuals avoid this. New responses are simulated from the fitted model, and each residual says where the observed value falls among its simulations. If the model is right, the residuals are uniform between 0 and 1, whatever the response distribution.

In R, the DHARMa package implements this check for generalized linear models and their mixed versions. A GitHub search in December 2026 found no Python port. pydharma aims to fill that gap for models fitted with statsmodels, and for any other model whose simulations you can supply.

## Planned scope for v0.1.0

- Quantile residuals for continuous and discrete responses, with ties broken at random.
- Simulation from statsmodels GLMs and count models, or from a matrix of simulations supplied by the user.
- Tests of uniformity, dispersion, zero inflation and outliers.
- Uniform QQ plot and residual plot with quantile lines.
- Three tutorials: a missing quadratic term, overdispersed counts and excess zeros.

Later versions add mixed models, Bayesian models (Bambi and PyMC), residuals aggregated by group, and tests of quantiles and of temporal and spatial autocorrelation. See [ROADMAP.md](ROADMAP.md).

## Planned API (not implemented yet)

```python
import statsmodels.api as sm

import pydharma as dh

fit = sm.GLM(y, X, family=sm.families.Poisson()).fit()
res = dh.simulate_residuals(fit, n=250, seed=123)

dh.test_uniformity(res)
dh.test_dispersion(res)
dh.test_zero_inflation(res)
dh.test_outliers(res)

dh.plot_qq_uniform(res)
dh.plot_residuals(res)
```

For a model fitted elsewhere, pass the simulations directly:

```python
res = dh.create_residuals(simulated, observed, fitted=fitted, integer_response=True)
```

This API is a draft and may change before v0.1.0.

## How correctness is checked

Residuals and tests are compared with DHARMa output computed from the same simulations. Reference values are produced by R scripts in [`tools/r/`](tools/r/) and stored as fixtures. A simulation study then checks that each test rejects a correct model about 5% of the time. Details are in [docs/validation.md](docs/validation.md).

## Installation

pydharma is not on PyPI yet. After the first release:

```bash
pip install pydharma
```

## Documentation

The documentation sources live in [`docs/`](docs/) and will be published with the first release. They cover the method ([docs/theory/](docs/theory/)), the validation plan and a map from DHARMa functions to pydharma.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). The project follows a clean-room rule: it is implemented from published papers and public documentation, not from the source code of DHARMa.

## Citation

See [CITATION.cff](CITATION.cff). If you use pydharma, please also cite DHARMa and the methods papers in [docs/references.md](docs/references.md), in particular Dunn and Smyth (1996).

## Acknowledgements

pydharma is an independent project. It is not affiliated with or endorsed by the authors of DHARMa, whose package and documentation define the behaviour it reproduces.

## License

[MIT](LICENSE)
