# Bellwether Mcp
**Narrated overview:** [watch the video (about a minute)](https://github.com/Knuckles-Team/bellwether-mcp/releases/download/video-0.1.0/final.mp4) ·
[poster frame](https://github.com/Knuckles-Team/bellwether-mcp/releases/download/video-0.1.0/poster.png)

## MCP

![PyPI - Version](https://img.shields.io/pypi/v/bellwether-mcp)
![MCP Server](https://badge.mcpx.dev?type=server 'MCP Server')
![PyPI - Downloads](https://img.shields.io/pypi/dd/bellwether-mcp)
![GitHub Repo stars](https://img.shields.io/github/stars/Knuckles-Team/bellwether-mcp)
![GitHub forks](https://img.shields.io/github/forks/Knuckles-Team/bellwether-mcp)
![GitHub contributors](https://img.shields.io/github/contributors/Knuckles-Team/bellwether-mcp)
![PyPI - License](https://img.shields.io/pypi/l/bellwether-mcp)
![GitHub](https://img.shields.io/github/license/Knuckles-Team/bellwether-mcp)
![GitHub last commit (by committer)](https://img.shields.io/github/last-commit/Knuckles-Team/bellwether-mcp)
![GitHub pull requests](https://img.shields.io/github/issues-pr/Knuckles-Team/bellwether-mcp)
![GitHub closed pull requests](https://img.shields.io/github/issues-pr-closed/Knuckles-Team/bellwether-mcp)
![GitHub issues](https://img.shields.io/github/issues/Knuckles-Team/bellwether-mcp)
![GitHub top language](https://img.shields.io/github/languages/top/Knuckles-Team/bellwether-mcp)
![GitHub language count](https://img.shields.io/github/languages/count/Knuckles-Team/bellwether-mcp)
![GitHub repo size](https://img.shields.io/github/repo-size/Knuckles-Team/bellwether-mcp)
![GitHub repo file count (file type)](https://img.shields.io/github/directory-file-count/Knuckles-Team/bellwether-mcp)
![PyPI - Wheel](https://img.shields.io/pypi/wheel/bellwether-mcp)
![PyPI - Implementation](https://img.shields.io/pypi/implementation/bellwether-mcp)

> **Documentation** — Installation, deployment, and usage across the API, CLI, MCP,
> and A2A agent interfaces are maintained in the
> [official documentation](https://knuckles-team.github.io/bellwether-mcp/).

---

## Overview

Crypto discovery/rankings/market caps (CoinMarketCap), Fed macro and liquidity
series with point-in-time vintages (FRED/ALFRED), and the FOMC decision
calendar (hike/cut/hold, sourced) — as an MCP tool surface and, through
`scion-sdk`'s declarative `mcp_tool` source adapter, as bounded,
checkpointed ingestion streams intended for EG's `finance-v1` world-model
ontology (`feat/finance-core`, not yet published — see AGENTS.md).

**Not a venue-specific OHLCV feed.** CoinMarketCap's general historical OHLCV
endpoint documents hourly/daily coverage only, not minute-level exchange
candles — pair this package with an `emerald-exchange` backend for tradable
bars and charts.

---

## Sources

| Ledger row | Sources | Target class (provisional) |
|---|---|---|
| EH-412 (crypto discovery/caps) | CoinMarketCap listings/quotes/global-metrics | `Instrument`, `MacroEvent` |
| EH-412 (Fed macro series) | FRED/ALFRED `series/observations`, `series/vintagedates` | `EconomicIndicator` |
| EH-412 (FOMC calendar) | Curated dataset, sourced to federalreserve.gov press releases | `MacroEvent` |
| EH-422 (macro/liquidity) | FRED named aliases: `WALCL`, `WDTGAL`, `M2SL`, `RRPONTSYD`, `WRESBAL`, `DGS10`, `DTWEXBGS` | `EconomicIndicator` |

`Instrument`, `EconomicIndicator` and `MacroEvent` are the design doc's own
proposed finance-v1 class names
(`plans/refactor/proposals/FINANCE-INTEGRATION-20260924.md` section 4/7).
EG's `feat/finance-core` branch, which owns finance-v1, has not published
anything yet as of this package's build — see AGENTS.md "Ontology mapping"
before trusting these as final.

---

## Tools

Nine MCP tools, one FastMCP server (`bellwether-mcp` console script):
`cmc_listings`, `cmc_quotes`, `cmc_global_metrics`, `fred_macro_series_aliases`,
`fred_series_observations`, `fred_series_observations_asof`,
`fred_series_vintage_dates`, `fomc_calendar_list`, `coinglass_macro_snapshot`.

Every tool is keyless except `cmc_*`, `fred_*` and `coinglass_*`, whose credentials are
resolved server-side through `scion_sdk.credentials`
(`BELLWETHER_CMC_API_KEY`, `BELLWETHER_FRED_API_KEY`, `BELLWETHER_COINGLASS_API_KEY`) — never accepted as a
tool argument. `fomc_calendar_list` reads a packaged, curated, sourced dataset
and needs no credential and no network.

The CoinGlass source serves bounded Bitcoin ETF flows, fear-and-greed
observations and Hyperliquid whale positions. Configure the API key and give
each source an operator-owned license tag. The source does not establish
redistribution rights or claim complete history.

For a matched per-fund flow and AUM, configure the `coinglass_etf_fund_flows`
source with a Bitcoin ETF `ticker` and `license_tag`. It joins CoinGlass's
[daily flow history](https://docs.coinglass.com/reference/etf-flows-history)
with its [per-ticker AUM history](https://docs.coinglass.com/reference/etf-aum)
only when their timestamps match. Missing or conflicting AUM refuses the read.
Each record retains the capture time of each provider response.

See [`AGENTS.md`](AGENTS.md) for architecture, the ontology-mapping
authority, the FOMC dataset's provenance, rate limits, and commands.

---

## Installation

```bash
uv pip install bellwether-mcp
```

---

## Documentation

The complete documentation is published as the
[official documentation site](https://knuckles-team.github.io/bellwether-mcp/) and is
the recommended reference for installation, deployment, and day-to-day operation.

---

## Repository Owners

<img width="100%" height="180em" src="https://github-readme-stats.vercel.app/api?username=example&show_icons=true&hide_border=true&&count_private=true&include_all_commits=true" />

![GitHub followers](https://img.shields.io/github/followers/example)
![GitHub User's stars](https://img.shields.io/github/stars/example)

---

## Contribute

Contributions are welcome! Please ensure code quality by running local checks before submitting pull requests:
- Format code using `ruff format .`
- Lint code using `ruff check .`
- Validate type-safety with `mypy .`
- Run test suites using `pytest`
