# Independently verified reference: Python project packaging

Source: independently verified documentation snippet (not course material).

## Dependency manifests

Use `requirements.txt` for simple projects listing exact package names, or
`pyproject.toml` with a `[project]` table for modern packaging:

```toml
[project]
name = "myapp"
version = "0.1.0"
dependencies = [
    "flask>=3.0",
    "pytest>=8.0",
]
```

## Running tests

From the project root, run `python -m pytest -q` for a quiet test run. The
exit code is zero when all tests pass and non-zero otherwise, which makes it
suitable for automated verification pipelines.

## Entry points

A console entry point is declared under `[project.scripts]` so the package
installs a command:

```toml
[project.scripts]
myapp = "myapp.cli:main"
```

## Key points

- Pin or range dependency versions; record them in a manifest.
- Tests must run with a plain `python -m pytest` invocation from the project root.
- Document the launch command in the README.
