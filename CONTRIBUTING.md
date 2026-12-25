# Contributing

Thanks for helping improve `Pipeline-Toolkit`. Contributions of bug reports, feature ideas, documentation, and code are welcome.

## Report a bug or suggest an improvement

Open an issue in the [GitHub repository](https://github.com/Hoang-Long2012/pipeline-toolkit/issues/new).

For a bug report, please include:

- A short description.
- Reproduction steps.
- What you expected to happen.
- What happened instead.
- Your package version.
- Your Python version.
- Traceback (if available).
- Additional context (if available).

## Set up the project

Install [uv](https://docs.astral.sh/uv/) and sync the development environment from the lockfile:

```bash
uv sync
```

The repository uses Python 3.15 for development.

The package itself supports Python 3.8 and newer.

## Make and check a change

Keep changes focused and follow the existing coding style (use tabs for Python indentation, spaces for Markdown indentation). Add or update tests for changed behavior, and update user-facing documentation when the public API or its behavior changes.

Before opening a pull request, run:

```bash
uv run poe check
```

This runs the project's configured quality checks and test suite.

If your changes involve the documentation, run `uv run poe docs`. You can also preview documentation locally with `uv run poe preview`.

When writing example code in a docstring, remember to indent using spaces instead of tabs so that it can be displayed correctly on the website.

If you change dependencies, regenerate `uv.lock` with `uv lock` and include the updated lockfile.

Do not edit the lockfile by hand.

## Open a pull request

Push your branch to your fork and [open a pull request against `main`](https://github.com/Hoang-Long2012/pipeline-toolkit/compare). In the pull request description, explain the problem and change, list the checks you ran, and link any related issue.
