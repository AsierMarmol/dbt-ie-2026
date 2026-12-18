# Decision 001 — Bronze, Silver and Gold folders

Accepted on 2026-12-14. Revised on 2026-12-18 to group source declarations and staging views in Bronze.

## Revision — Keep source work together

The original layout placed staging in Silver. We now keep each source's first view and its tests beside the source declarations. This makes single-source work easier to find and reserves Silver for intermediate logic. Keep `sources.yml` as the shared source registry, with a separate SQL and YAML pair per staging model. The folder change leaves raw records, warehouse schemas and model names intact.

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
| `models/staging/` | `models/bronze/` | One cleaned view per source, named `stg_*` |
| `models/intermediate/` | `models/silver/intermediate/` | Joins and calculations named `int_*` |
| `models/marts/` | `models/gold/` | Reporting models named `dim_*` or `mart_*` |

Keep model YAML alongside SQL. Apply the same mapping to compiled paths and folder-specific settings in `dbt_project.yml`. The warehouse schemas and source name `raw` stay unchanged. Bronze adds no data copies.

## Course command changes

| Course selector | Our selector |
|---|---|
| `-s staging` | `-s bronze` |
| `-s intermediate` | `-s silver` |
| `-s marts` | `-s gold` |

For an initial build, run Bronze before Silver or use a full build. The Bronze selection also runs the source tests. To list source declarations by folder, use the explicit path selector shown below. Verify selections because an empty selection can exit successfully.

## Validation on DuckDB

On 2026-12-18 we compared the original and revised layouts. All six models had identical compiled SQL, column types and rows. The dependency graph and test identities were unchanged. Bronze passed five staging views and 20 tests, including two source tests. Silver passed one intermediate view. The full build passed all 26 checks. SQLFluff and docs generation passed.

```bash
dbt ls -s path:models/bronze --resource-type source
dbt ls -s bronze --resource-type model
dbt ls -s silver --resource-type model
dbt build --target local -s bronze
dbt build --target local -s silver
dbt build --target local --no-partial-parse
sqlfluff lint models/
```

## Reversing the decision

Move files back using the table above and restore the course selectors and any folder-specific settings. Rebuild and compare the model outputs again.
