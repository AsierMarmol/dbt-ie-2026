# Decision 003 — Review source schema changes before adoption

Accepted 2026-12-18. Keep explicit staging projections. Review automated detection in Sessions 11 and 13.

## Current behavior

Each Bronze staging view lists its output columns. A source CTE may use `select *` internally. Only explicitly selected columns reach downstream models. This keeps new fields out of reports until someone checks their meaning, sensitivity and intended use.

In an isolated DuckDB check, adding `loyalty_points` to `raw.customers` left all 13 [customer staging](../../models/bronze/stg_customers.sql) columns unchanged. Removing the required `customer_id` caused the compiled query to fail.

Two gaps remain. [Local ingestion](../../create_db.py) creates missing tables and preserves existing ones, so replacing a Parquet file alone can leave the warehouse schema stale. The [metadata lookup](../../scripts/source_context.py) compares generated catalog and manifest column names for a documented source after docs regeneration. It does not inspect Parquet files, detect type changes or run automatically.

## Review triggers

| Change | Proposed response for review |
|---|---|
| New column | Flag for review. Check business need and sensitivity before adding it to staging. Record intentional exclusions. |
| Missing or renamed required column | Block dependent builds until the mapping is resolved. Confirm renames with the source owner. |
| Type change | Check cast safety, precision and downstream meaning. Block incompatible changes. |

In Session 11, identify the authoritative schema for each source and agree on required columns and types. In Session 13, evaluate comparisons between incoming files, loaded tables and approved metadata before enabling CI alerts. Keep the [testing policy](../standards/metadata.md#data-tests-and-severity) in scope to avoid duplicate checks.

For an approved change, update the affected source and model YAML, staging SQL and relevant tests together. Rebuild downstream models and review the resulting schema before merging.
