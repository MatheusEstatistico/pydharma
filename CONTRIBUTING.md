# Contributing to pydharma

Thanks for your interest. pydharma is in pre-alpha: the design is documented in [`docs/`](docs/) and the plan in [ROADMAP.md](ROADMAP.md). Issues that question the design are as welcome as code.

## Ground rules

- **Clean room.** pydharma is implemented from published papers and public documentation. Do not read or copy the source code of DHARMa (GPL) or of other GPL packages while working on pydharma. Comparing against their output is fine and expected.
- **Every number is checked.** A change that alters numerical output needs a test against a fixture generated in R (see [`tools/r/`](tools/r/)) or against an analytical result, with the tolerance stated in the test.
- **Randomness is explicit.** Every function that draws random numbers takes a `seed` and uses its own `numpy.random.Generator`. Nothing reads or changes NumPy's global random state.
- **Cite the method.** The docstring of each statistical function names the paper that defines the method, with its DOI.

## Development setup

The project uses [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/MatheusEstatistico/pydharma.git
cd pydharma
uv sync                     # creates .venv with the dev dependency group
uv run pre-commit install   # runs ruff and basic checks on every commit
```

Once the package code exists:

```bash
uv run pytest               # tests
uv run mypy src             # type checks
```

To build the documentation:

```bash
uv sync --only-group docs --no-install-project
uv run --no-sync sphinx-build -b html docs docs/_build/html
```

`uv sync` also writes `uv.lock`; commit it so that everyone works with the same versions.

## Style

- Formatting and linting with ruff, configured in `pyproject.toml`.
- Type hints on all public functions; mypy in strict mode.
- NumPy-style docstrings.
- Tests with pytest and, for invariances, hypothesis.
- Public functions named `test_*` set `__test__ = False` (mypy needs `# type: ignore[attr-defined]` on that line). Otherwise pytest collects them as tests in any module that imports them.
- Formulas in `docs/` must also render on GitHub: use ```` ```math ```` blocks for display formulas and `\mathrm{...}` instead of `\operatorname{...}`.

## Pull requests

- Keep each pull request focused on one change.
- Add an entry to `CHANGELOG.md` under *Unreleased*.
- Fill in the checklist of the pull request template.
- Write commit messages with a short imperative subject line; [Conventional Commits](https://www.conventionalcommits.org/) prefixes such as `feat:`, `fix:` and `docs:` are welcome.

## Supported versions

pydharma supports the Python versions that current releases of NumPy and SciPy support. Today that means Python 3.12 or newer.

## Releasing (maintainers)

One-time setup:

1. On PyPI and TestPyPI, add a trusted publisher for this repository, with workflow `release.yml` and environments `pypi` and `testpypi`.
2. In the repository settings, create the environments `pypi` and `testpypi`, optionally with required reviewers.
3. Once the repository is public, set GitHub Pages to deploy from GitHub Actions, turn on private vulnerability reporting, and enable the repository in Zenodo, so that each release gets a DOI.

Each release:

1. Update `version` in `pyproject.toml` and move the *Unreleased* notes in `CHANGELOG.md` under the new version.
2. Commit, then tag and push the tag: `git tag vX.Y.Z && git push origin vX.Y.Z`.
3. The release workflow builds the distributions, publishes them to TestPyPI and then to PyPI, and creates the GitHub release.
