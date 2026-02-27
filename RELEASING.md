# Releasing

`sentinos-sdk-core` should be published before the higher-level `sentinos` package since `sentinos` depends on it.

## One-time setup

1. Create a PyPI project token with scope limited to `sentinos-sdk-core`.
2. Export it as an environment variable:

```bash
export TWINE_USERNAME="__token__"
export TWINE_PASSWORD="pypi-<your-token>"
```

## Build + validate

```bash
python3 -m venv .venv && source .venv/bin/activate
python -m pip install --upgrade pip
pip install -U build twine ruff

python -m ruff check sentinos_core
rm -rf dist
python -m build
python -m twine check dist/*
```

## Publish

TestPyPI first:

```bash
python -m twine upload --repository testpypi dist/*
```

Then PyPI:

```bash
python -m twine upload dist/*
```

