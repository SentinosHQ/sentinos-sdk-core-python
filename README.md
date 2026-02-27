# `sentinos-sdk-core` (Python)

[![PyPI](https://img.shields.io/pypi/v/sentinos-sdk-core.svg)](https://pypi.org/project/sentinos-sdk-core/)
[![Python](https://img.shields.io/pypi/pyversions/sentinos-sdk-core.svg)](https://pypi.org/project/sentinos-sdk-core/)
[![CI](https://github.com/SentinosHQ/sentinos-sdk-core-python/actions/workflows/ci.yml/badge.svg)](https://github.com/SentinosHQ/sentinos-sdk-core-python/actions/workflows/ci.yml)
[![License](https://img.shields.io/pypi/l/sentinos-sdk-core.svg)](LICENSE)

<p>
  <img src="assets/sentinos-mark.png" alt="Sentinos" width="72" />
</p>

![Sentinos](assets/og-default.png)

`sentinos-sdk-core` is the low-level, generated (OpenAPI) Python client for the Sentinos API.

Most users should install the higher-level wrapper SDK instead:

```bash
pip install sentinos
```

## Install

```bash
pip install sentinos-sdk-core
```

## Usage

Create a client:

```python
import os

from sentinos_core import AuthenticatedClient
from sentinos_core.api.default import kernel_get_runtime_metrics

client = AuthenticatedClient(
    base_url="https://api.sentinos.ai",
    token=os.environ["SENTINOS_ACCESS_TOKEN"],
)

metrics = kernel_get_runtime_metrics.sync(client=client)
print(metrics)
```

Async:

```python
import os

from sentinos_core import AuthenticatedClient
from sentinos_core.api.default import kernel_get_runtime_metrics

client = AuthenticatedClient(
    base_url="https://api.sentinos.ai",
    token=os.environ["SENTINOS_ACCESS_TOKEN"],
)

async def main() -> None:
    metrics = await kernel_get_runtime_metrics.asyncio(client=client)
    print(metrics)
```

## Notes

- Endpoints are grouped under `sentinos_core.api.default.*` (and other tag modules when tags are present).
- Each endpoint module provides `sync`, `sync_detailed`, `asyncio`, and `asyncio_detailed`.
- Models are under `sentinos_core.models.*`.

## Building / publishing

See `RELEASING.md`.
