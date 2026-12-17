# CONN-BELLWETHER-MCP-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.finance.bellwether-mcp — bellwether-mcp

Owner: bellwether-mcp. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `bellwether-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## User Scenarios & Testing

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `bellwether-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Test: `tests/test_default_content_surfaces.py::test_default_content_surfaces`.

### Edge Cases

- If `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.

## Requirements

- **FR-001**: Default content. Rows: `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R001`.
- **FR-002**: Crypto analyst agent. Rows: `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R003`.
- **FR-003**: Macro analyst agent. Rows: `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R004`.
- **FR-004**: Bellwether operator agent. Rows: `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R005`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R001`.
- **SC-002**: The prompt `bellwether-crypto-analyst` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R003`.
- **SC-003**: The prompt `bellwether-macro-analyst` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R004`.
- **SC-004**: The prompt `bellwether-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R005`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R003` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R004` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-BELLWETHER-MCP-CONNECTOR-CONTENT-R005` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
