# CONN-BELLWETHER-MCP-CONNECTOR-CONTENT — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

`pyproject.toml` declares `bellwether-mcp` as the connector identity. `create_mcp_server` resolves the packaged content of `bellwether_mcp` from it.

## Technical Context

- **Language/Version**: Python 3.14 (floor 3.12)
- **Primary Dependencies**: scion-sdk, fastmcp
- **Storage**: N/A; the connector stores nothing
- **Testing**: pytest; the proof level each row names
- **Target Platform**: Linux containers
- **Project Type**: connector (MCP server)
- **Performance Goals**: N/A
- **Constraints**: one tool per API operation; shared capabilities come from the SDK
- **Scale/Scope**: 1 rows

## Constitution Check

- One owner per concept: pass. The connector owns one external system's calls, mappings and tools only.
- Connectors depend on the SDK and are called through arbora: pass.
- No ratchets: pass. The rows add no suppression.

## Project Structure

```text
pyproject.toml  existing
tests/test_default_content_surfaces.py  existing
```

## Phase 0: Research

No unknowns. Each row names the code it touches.

## Phase 1: Design

The rows are delivered in place; the design is the caller chain below.

## Phase 2: Task approach

`tasks.md` holds one task line per row, producer first.

## Complexity Tracking

None. The constitution check passed.

## Build contract

The repository pre-commit hooks apply: `ruff-format`, `connector-standard`, `secrets`, `tests-fast`. Each row names its proving test. No suppression and no duplicate implementation.

## Production caller chain

1. `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R001`: the scion_sdk.connector entry point bellwether-mcp in pyproject.toml resolves to bellwether_mcp/__init__.py::connector, and bellwether_mcp/mcp/server.py::build_server passes scion_sdk.mcp.content.ConnectorContent.for_package so the server lists the packaged skill, ontology and prompt surfaces.
2. `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R003`: MCP `prompts/list` -> `bellwether_mcp/prompts/bellwether-crypto-analyst.json` served by the SDK from the package.
3. `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R004`: MCP `prompts/list` -> `bellwether_mcp/prompts/bellwether-macro-analyst.json` served by the SDK from the package.
4. `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R005`: MCP `prompts/list` -> `bellwether_mcp/prompts/bellwether-operator.json` served by the SDK from the package.

## Cross-repo seams

none. The cited owner rows are library capabilities the connector calls in process; spec.md names them.
