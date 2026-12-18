# Portfolio metadata standard

[Decision 002](../decisions/002-documentation-standards.md) explains the rationale. Apply this standard as each asset enters scope.

## Write once

Use dbt YAML for business meaning. Describe what one row represents, how to join safely, and limitations that affect use. Keep simple column descriptions to one sentence. Add units, null meanings and exceptions where known. Keep SQL in models and executable expectations in tests.

| Layer | Document |
|---|---|
| Bronze | Source meaning, units, limitations and the renames, casts and exclusions in each staging view |
| Silver | Changes in grain, join cardinality, aggregations and handling of missing values |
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

## Data tests and severity

Before adding a check, ask four questions.

1. **Is the expectation confirmed?** Record unresolved assumptions in the [review tracker](../review-later.md) with the evidence needed to decide.
2. **Where does the risk arise?** Check source integrity and staging in Bronze, joins and aggregations in Silver, and approved reporting rules in Gold.
3. **Is the risk already covered?** Repeat a check across layers only for a distinct failure mode.
4. **What action would a failure trigger?** Block unsafe results, warn when continued processing is safe and someone can act, or record an observation when no action is due.

Keep executable rules beside the relevant asset in YAML when using generic tests. Use the course project's dbt 1.8 syntax with test arguments directly under the test name.

**Errors** block the affected downstream build. All ten Session 2 checks use dbt's default error severity. A missing or repeated primary key breaks the one-row-per-entity assumption. A customer reference with no matching profile leaves an order unassigned. Unexpected categories need review before reporting. Email uniqueness is a course expectation, not proof that email identifies a customer.

**Warnings** allow the build to continue under the default settings. Use `config: {severity: warn}` only when the impact is tolerable and someone can investigate. Record the response, owner and review trigger before enabling a warning. Never downgrade a failure just to get a green build. Unconfirmed rules belong in the [review tracker](../review-later.md), not in automated alerts.

**Coverage limits** — In this project, `unique`, `relationships` and `accepted_values` do not reject nulls. Add `not_null` separately for mandatory fields. The raw order key checks detect bad input. Rechecking the staging key protects against a transformation introducing nulls or duplicating orders. Today's staging view is a direct projection, so the checks currently overlap. Do not copy this pair to every layer by default.

### Hands-on 5 failure review

The [exercise](../../class_material/02_environment_sources_first_models.md#L664) started with four allowed order statuses. One distinct value failed across 39 orders. The course confirmed `refunded` as legitimate, so we changed the expectation in [stg_orders.yml](../../models/bronze/stg_orders.yml). We preserved the source records and kept error severity.

| Local run | Passed | Warnings | Errors | Skipped |
|---|---:|---:|---:|---:|
| Initial status list | 5 | 0 | 1 | 1 |
| Added refunded | 7 | 0 | 0 | 0 |
| Added [customer checks](../../models/bronze/stg_customers.yml) | 11 | 0 | 0 | 0 |
| Added [source key checks](../../models/bronze/sources.yml) | 13 | 0 | 0 | 0 |

The skipped model was `int_customer_orders`, which depends on the failed staging model. A skip prevents that rebuild. An existing view can still be present.

For future failures, inspect the failing test and compiled SQL before rerunning. Use aggregate evidence to distinguish an unexpected category from the number of affected records. Confirm the rule with the source or business owner before changing data or expectations. Record unresolved issues with a review trigger.

```bash
uv run dbt show --target local --inline "select order_status, count(*) as orders from {{ ref('stg_orders') }} group by 1" --limit 100
uv run dbt test --target local -s source:raw.orders
uv run dbt build --target local
```

The table records a historical checkpoint. Expect the totals to grow as models and tests are added.
