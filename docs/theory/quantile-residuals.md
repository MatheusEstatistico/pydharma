# Quantile residuals

A quantile residual says where an observation falls within the distribution that the fitted model predicts for it. If the model is right, these positions are uniform between 0 and 1, whatever the response distribution.

## Why not Pearson or deviance residuals

With count or binary responses, Pearson and deviance residuals fall on curves, one for each observed value, and their distribution changes with the fitted mean even when the model is right. Quantile residuals have the same reference distribution for every observation.

[Feng, Li and Sadeghpour (2020)](https://doi.org/10.1186/s12874-020-01055-2) compared residuals in simulations with negative binomial and zero-inflated Poisson data. Normality tests on randomized quantile residuals kept a type I error near 5%, while the same tests on Pearson and deviance residuals rejected correct models far too often. The authors also warn that power is low when the sample is small and the departure from the model is minor.

## Exact definition

[Dunn and Smyth (1996)](https://doi.org/10.1080/10618600.1996.10474708) start from the fitted distribution function $F$. For a continuous response:

```math
r_i = \Phi^{-1}\left(F(y_i; \hat\mu_i, \hat\phi)\right)
```

For a discrete response, $F$ jumps at $y_i$ and the residual uses a uniform draw on the jump:

```math
\begin{aligned}
r_i &= \Phi^{-1}(u_i), & u_i &\sim U(a_i, b_i] \\
a_i &= \lim_{y \uparrow y_i} F(y; \hat\mu_i, \hat\phi), & b_i &= F(y_i; \hat\mu_i, \hat\phi)
\end{aligned}
```

Under the true model these residuals are standard normal, apart from the sampling variability of the estimates. The draw changes from run to run, so the authors recommend plotting four realizations and ignoring any pattern that does not repeat.

## Simulation-based definition

DHARMa replaces $F$ by the empirical distribution of $B$ responses simulated from the fitted model, and keeps the residual on the uniform scale. With simulations $\tilde y_{i1}, \dots, \tilde y_{iB}$ for observation $i$:

```math
a_i = \frac{1}{B} \sum_{b=1}^{B} \mathbf{1}(\tilde y_{ib} < y_i), \qquad
b_i = \frac{1}{B} \sum_{b=1}^{B} \mathbf{1}(\tilde y_{ib} \le y_i), \qquad
r_i \sim U(a_i, b_i)
```

When no simulation equals the observation, $a_i = b_i$ and the residual is that value. When some do, the draw breaks the ties. The method therefore needs no flag that says whether the response is discrete.

> [!IMPORTANT]
> The DHARMa manual describes this procedure in words, without the formula. Treat the definition above as a working version until the interval check in the [validation plan](../validation.md) confirms it.

Three consequences matter for the tests:

- The residual is exactly 0 when every simulation lies above the observation, and exactly 1 when every simulation lies below it.
- For a continuous response and known parameters, $B r_i$ takes each value $0, 1, \dots, B$ with probability $1/(B + 1)$. Residuals therefore lie on a grid, and ties between them are common.
- Estimating the parameters pulls the fitted model towards the data. The residuals look slightly more uniform than they should, and tests can reject less often than their nominal level.

> [!TIP]
> With $K_i$ simulations below the observation and $T_i$ equal to it, $(K_i + U_i (T_i + 1)) / (B + 1)$ with $U_i \sim U(0, 1)$ is exactly uniform for any $B$, as long as the observation and its simulations are exchangeable. v0.1 follows DHARMa instead; this variant is a candidate option for a later version.

## Normal scale

`to_normal()` applies $\Phi^{-1}$ for users who prefer normal residuals. Residuals of 0 and 1 become minus and plus infinity, so the method needs an argument that replaces them with finite values, as `residuals()` has in DHARMa.
