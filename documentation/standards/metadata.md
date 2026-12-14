# Portfolio metadata standard

[Decision 002](../decisions/002-documentation-standards.md) explains the rationale. Apply this standard as each asset enters scope.

## Write once

Use dbt YAML for business meaning. Describe what one row represents, how to join safely, and limitations that affect use. Keep simple column descriptions to one sentence. Add units, null meanings and exceptions where known. Keep SQL in models and executable expectations in tests.

| Layer | Document |
|---|---|
| Bronze | Original meaning, formats, units and observed source limitations |
| Silver | Changes in grain, casts, exclusions, join cardinality and how missing values are handled |
| Gold | Metric definitions, time basis, exclusions, currency and safe aggregations |

Distinguish confirmed rules backed by a business source from observations scoped to a dataset. Label unresolved assumptions as questions for review. Never infer revenue recognition from an order total or an approved relationship from matching IDs.

## Project-specific dbt metadata

Use these properties under `meta` with the project's dbt 1.8 syntax. They describe intent. dbt does not enforce them.

| Scope | Key | Meaning |
|---|---|---|
| Table or model | `grain` | Required for documented assets. State what one row represents. |
| Table or model | `domain` | Business area when known, such as `ecommerce`. |
| Table or model | `primary_key` | List of columns intended to identify a row. Verify uniqueness separately. |
| Column | `semantic_type` | Use a meaningful role when helpful. Current roles are `identifier`, `datetime`, `category`, `monetary_amount` and `currency_code`. |
| Column | `currency_column` | For a monetary amount, name the currency code field on the same row. |

## Retrieve only the context needed

Run from the project root. Refresh after source, schema or documentation changes.

```bash
uv run dbt docs generate --target local
uv run python scripts/source_context.py raw.orders
uv run python scripts/source_context.py raw.orders total_amount
```

The [lookup](../../scripts/source_context.py) reads the latest local manifest and catalog. It compares column names, checks descriptions and grain, and verifies key and currency references. Pass a column to see its meaning, physical type and metadata with the table's join warning. It does not query live data or check artifact freshness.

For AI-assisted work, start with the relevant field. Expand to its dependencies or SQL only when needed. Use aggregate checks for evidence, avoid customer records in prompts and keep generated artifacts local. For a wider question, inspect the relevant models and tests before drawing conclusions.
