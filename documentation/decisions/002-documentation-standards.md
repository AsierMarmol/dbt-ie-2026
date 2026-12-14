# Decision 002 — Documentation for people and AI assistants

Accepted 2026-12-14. Strategy 2, Option E applies to this analytics engineering portfolio.

> Document business meaning for humans, structure important context for machines, and automate everything that can be reliably derived from the data and code.

## Why

The [Session 2 bonus](../../class_material/02_environment_sources_first_models.md) asks for order column descriptions. Short labels alone leave analysts guessing about joins and revenue. Hand-maintaining every type, relationship and statistic across multiple files increases drift and the context an assistant must read. We chose readable dbt descriptions and a small [metadata vocabulary](../standards/metadata.md).

## Consequences

Document each asset as we work on it, starting with [raw.orders](../../models/bronze/sources.yml). Keep the definition beside the asset. Introduce a shared definition only when multiple assets need it. Use local tools to extract relevant context from generated artifacts. Regenerate docs after changes because the lookup reads a snapshot.

## Initial evidence

In the local course snapshot, all 2,500 order IDs were distinct. The amount formula documented in the source matched all orders within half a cent. For both billing and shipping, all address IDs matched an address but 2,499 of 2,500 matched a different customer. This limits how we can use the join. No revenue or ownership policy follows from these observations.

dbt generated the catalog and manifest. The lookup verified descriptions and catalog coverage for all 14 columns. These checks cannot establish business correctness. Revisit observations when the source changes.
