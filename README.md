# sentinos-sdk-core (Python)

[![PyPI](https://img.shields.io/pypi/v/sentinos-sdk-core.svg?cacheSeconds=300)](https://pypi.org/project/sentinos-sdk-core/)
[![Python](https://img.shields.io/pypi/pyversions/sentinos-sdk-core.svg)](https://pypi.org/project/sentinos-sdk-core/)
[![CI](https://github.com/SentinosHQ/sentinos-sdk-core-python/actions/workflows/ci.yml/badge.svg)](https://github.com/SentinosHQ/sentinos-sdk-core-python/actions/workflows/ci.yml)
[![License](https://img.shields.io/pypi/l/sentinos-sdk-core.svg)](LICENSE)

`sentinos-sdk-core` is the low-level generated Python client for the Sentinos API.

Most users should install the higher-level SDK:

```bash
pip install sentinos
```

## Install

```bash
pip install sentinos-sdk-core
```

## Usage

```python
import os

from sentinos_core import AuthenticatedClient
from sentinos_core.api.default import kernel_get_runtime_metrics

client = AuthenticatedClient(
    base_url="https://<your-sentinos-api-host>",
    token=os.environ["SENTINOS_ACCESS_TOKEN"],
)

metrics = kernel_get_runtime_metrics.sync(client=client)
print(metrics)
```

Async variant:

```python
import os

from sentinos_core import AuthenticatedClient
from sentinos_core.api.default import kernel_get_runtime_metrics

client = AuthenticatedClient(
    base_url="https://<your-sentinos-api-host>",
    token=os.environ["SENTINOS_ACCESS_TOKEN"],
)

async def main() -> None:
    metrics = await kernel_get_runtime_metrics.asyncio(client=client)
    print(metrics)
```

## Notes

- Endpoint modules expose `sync`, `sync_detailed`, `asyncio`, and `asyncio_detailed`.
- Generated models are under `sentinos_core.models.*`.

## Development

```bash
python3 -m venv .venv && source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -U build twine ruff
python -m pip install -e .
python -m ruff check sentinos_core
python -m build
python -m twine check dist/*
```

## Resources

- Documentation: [https://docs.sentinoshq.com/sdk/](https://docs.sentinoshq.com/sdk/)
- Repository: [https://github.com/SentinosHQ/sentinos-sdk-core-python](https://github.com/SentinosHQ/sentinos-sdk-core-python)
- Issues: [https://github.com/SentinosHQ/sentinos-sdk-core-python/issues](https://github.com/SentinosHQ/sentinos-sdk-core-python/issues)
- Release guide: `RELEASING.md`
