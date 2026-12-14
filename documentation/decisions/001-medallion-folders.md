# Decision 001 — Bronze, Silver and Gold folders

Accepted on 2026-12-14 for this course workspace.

## Why we diverged from the course

[Session 2](../../class_material/02_environment_sources_first_models.md) puts staging and intermediate models directly under `models/`. [Session 4](../../class_material/04_modeling_sql_modularity_python.md) explains the course naming conventions. We chose Medallion folders to show how raw data becomes reporting data. Keeping the course filenames lets us reuse examples with `source()`, `ref()` and model selectors such as `+stg_orders`.

## How this fits the course requirements

The [syllabus assessment](../syllabus_2.md#L480) requires staging, intermediate business logic and production marts. It does not prescribe exact folder names. Our layout keeps all three responsibilities. The trade-off is extra nesting and the need to translate folder selectors.

The [Open-Meteo group project](../../assignments/open_meteo_group_project/README.md#L346) explicitly allows a different structure if it is easy to understand. Its [required modeling layers](../../assignments/open_meteo_group_project/README.md#L173) still apply. That permission is specific to that assignment.

For everyday exercises, translate example paths using the table below. If an exercise or grader explicitly requires an exact path, use that path for the deliverable. Discuss any conflict before changing the shared layout.

## Decision

| Course location | Our location | Contents |
|---|---|---|
| `models/sources.yml` | `models/bronze/sources.yml` | Declarations for the existing raw tables |
| `models/staging/` | `models/silver/staging/` | One cleaned view per source, named `stg_*` |
| `models/intermediate/` | `models/silver/intermediate/` | Joins and calculations named `int_*` |
| `models/marts/` | `models/gold/` | Reporting models named `dim_*` or `mart_*` |

Keep model YAML alongside SQL. Apply the same mapping to compiled paths and folder-specific settings in `dbt_project.yml`. The warehouse schemas and source name `raw` stay unchanged. Bronze adds no data copies.

## Course command changes

| Course selector | Our selector |
|---|---|
| `-s staging` | `-s silver.staging` |
| `-s intermediate` | `-s silver.intermediate` |
| `-s marts` | `-s gold` |

Use `-s silver` to select both Silver folders. With dbt Core 1.8.0 the old `-s staging` selected zero nodes and still exited successfully. Check the selected names before relying on a successful exit. Translate paths in course exercises and check any submission rules that specify exact paths.

## Validation on DuckDB

On the decision date we rebuilt the original folder layout in a temporary copy and compared it with a fresh build of the new layout. Both found 14 sources and built both views. Compiled SQL, relation names, dependencies, column names, types and every row matched across layouts. The comparison covered 2,500 orders and 1,500 customers. SQLFluff passed.

Recheck the current layout from the project root with these commands.

```bash
dbt ls --resource-type source
dbt ls -s silver.staging --resource-type model
dbt build --target local -s silver.staging
dbt build --target local --no-partial-parse
sqlfluff lint models/silver
```

The staging selection should include `stg_orders` and `stg_customers`. At adoption there were no dbt data tests. BigQuery was unconfigured. Verify `dbt ls -s silver.intermediate` and `dbt ls -s gold` as models are added to those folders.

## Reversing the decision

Move files back using the table above and restore the course selectors and any folder-specific settings. Rebuild and compare the model outputs again.
