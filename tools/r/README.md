# R reference fixtures

The scripts in this folder will generate the reference values that pydharma is tested against. They run outside CI, on a machine with R, DHARMa and MASS installed, and their output is committed to `tests/fixtures/`.

## Planned script: `make_fixtures.R`

For each case listed in `docs/validation.md`, the script will:

1. Simulate the data with `createData()`. Set `randomEffectVariance = 0` in the call: the default of 1 adds a group effect that a plain GLM does not model.
2. Fit the model with `glm()` or `MASS::glm.nb()`.
3. Run `simulateResiduals(fittedModel, n = 250, seed = 123)`.
4. Run `testUniformity()`, `testDispersion()`, `testZeroInflation()` and `testOutliers()` with `plot = FALSE`, and `testOutliers()` with both `type = "binomial"` and `type = "bootstrap"`.
5. Write the simulations, the observed response, the fitted values from `getFittedResponse()`, the residuals and the test results to `tests/fixtures/`.

## Rules

- Stop if DHARMa is older than 0.5.1, because earlier versions compute the dispersion test wrongly for binomial models with several trials.
- Record `R.version.string` and the versions of DHARMa and MASS in every fixture.
- Write numbers with 17 significant digits, so that they are read back exactly.
- Never edit fixtures by hand: regenerate them and review the diff.
- Keep this code independent of pydharma: it only calls DHARMa and writes its output.
