# Bellwether

[Pages](https://knuckles-team.github.io/bellwether-mcp/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=bellwether-mcp) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/bellwether-mcp)](https://pypi.org/project/bellwether-mcp/) [![License](https://img.shields.io/pypi/l/bellwether-mcp)](LICENSE) [![CI](https://github.com/Knuckles-Team/bellwether-mcp/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/bellwether-mcp/actions/workflows/connector.yml)

Read crypto market rankings and quotes, US Federal Reserve economic series as they were known on any past date, and the Fed's rate-decision calendar.

## What you can ask

- What are the ten largest cryptocurrencies by market cap right now?
- What did the Fed funds rate series look like as published on 2022-06-01?
- List the last few FOMC decisions with the target range and whether they hiked, cut or held.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Bellwether tools")`. Arbora serves this connector as the fleet server `bellwether-mcp`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `bellwether-mcp`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install bellwether-mcp
bellwether-mcp --transport stdio
```

## Example

Returns the recent Federal Reserve rate decisions with date, outcome and target range; needs no key and changes nothing.

```python
act(
    op="fleet.call",
    params={
        "server": "bellwether-mcp",
        "tool": "fomc_calendar_list",
        "arguments": {},
    },
)
```

## Tools by purpose

9 tools; 9 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Crypto market data | Get market-cap rankings, quotes for chosen symbols and total market figures such as dominance and 24 hour volume. | none |
| Economic series | Read Federal Reserve economic series, see every date a series was revised, and read it exactly as published on a past date. | none |
| Fed decision calendar | List Federal Open Market Committee decisions with date, outcome, target range and source link. | none |
| Licensed ETF flow data | Read a bounded snapshot of licensed Bitcoin ETF flow and sentiment data, when the operator supplies the licence tag and a key. | none |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `BELLWETHER_CMC_API_KEY` | no | Your CoinMarketCap key; needed for the crypto market tools. |
| `BELLWETHER_FRED_API_KEY` | no | Your FRED key; needed for the economic series tools. |
| `CONTACT_EMAIL` | no | Contact address sent in the User-Agent of requests to public data sources. |
| `USER_AGENT` | no | Override the User-Agent sent to data sources. |
| `CMC_BASE_URL` | no | Override the crypto market data endpoint. |
| `FRED_BASE_URL` | no | Override the economic series endpoint. |
| `FOMC_SOURCE_URL` | no | Override the source of the rate-decision calendar. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
