# CONN-BELLWETHER-MCP-HTTP — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Level | Setup and input | Expected observation | Evidence |
|---|---|---|---|---|---|
| T-001 | FR-001 | Unit | A `Clients()` instance. | Each endpoint limiter is an SDK `RateLimiter` with the endpoint's interval. |  |
| T-002 | SC-001 | Unit | The `bellwether_mcp.http_clients` module. | The module has no `RateLimiter` attribute. |  |

| T-003 | `CONN-BELLWETHER-MCP-HTTP-R002` | Integration | A redirect-following client receives a provider redirect for each keyed operation. | The original request occurs and no second host receives the key. | `tests/test_api_coinmarketcap.py::test_api_key_is_not_forwarded_on_redirect` |

## Negative and boundary cases

The SDK tests cover zero and negative intervals and concurrent callers.

## Quality and release proof

Run `uv run pytest tests/test_sdk_rate_limiter.py`.

## Adoption of scion-sdk 0.10.0 (`CONN-BELLWETHER-MCP-HTTP-R003`)

| Requirement | Test | Observation |
|---|---|---|
| `CONN-BELLWETHER-MCP-HTTP-R003` | `tests/test_scion_sdk_0_10_imports.py::test_every_scion_sdk_import_resolves_on_the_pinned_release` | Every `scion_sdk` import resolves on the pinned release; a removed path fails the test. |

## Row test entries

- `CONN-BELLWETHER-MCP-HTTP-R004`: `tests/test_scion_sdk_served.py::test_the_installed_scion_sdk_satisfies_every_declared_requirement` — reads every scion-sdk requirement from pyproject.toml, asserts the installed scion-sdk satisfies each, and drives the SDK RefusalError the served refusals ride on.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-BELLWETHER-MCP-HTTP-R004` | n/a: the row reads a manifest and the installed distribution, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: an unsatisfied requirement fails the bound test whole | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-BELLWETHER-MCP-HTTP-R004` (the bound test fails when the installed scion-sdk leaves a declared range) |
