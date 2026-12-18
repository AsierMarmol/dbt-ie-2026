# Session 2 review

**Verdict for [PR #1](https://github.com/AsierMarmol/dbt-ie-2026/pull/1)** — Ready for review as a local course submission. The models support exploration and counting all recorded orders per customer. Revenue, customer acquisition and address ownership remain open business questions.

Reviewed the committed implementation at `3d7353a` on 2026-12-14. The [reproduction steps](../README.md#reproduce-the-session-2-review) use DuckDB. BigQuery, dashboard approval and warehouse permissions are outside this validation.

## Instructor checklist

| Step | Evidence |
|---|---|
| [1. Environment](../class_material/02_environment_sources_first_models.md#L138) | Exported tracked files into a clean directory. The lock check, isolated Python installation, dbt packages, raw load and connection check passed. All 14 sources matched the Parquet data. |
| [2. Explore](../class_material/02_environment_sources_first_models.md#L334) | Counts matched the answer key for all five statuses and four customer segments. Raw order dates are text spanning 2023-12-23 to 2025-12-22. All 14 order fields have descriptions. |
| [3. Staging](../class_material/02_environment_sources_first_models.md#L444) | All 14 order fields retained. Order status renamed and timestamp cast. Customers retain 13 fields, cast registration to a date and omit both precomputed totals. |
| [4. Dependencies](../class_material/02_environment_sources_first_models.md#L548) | Verified both staging parents and their raw sources in the manifest. Compared every customer against a separate raw left join. All 1,500 rows matched, including 324 customers with zero orders. Counts sum to 2,500. Only 250 agree with the precomputed customer total. |
| [5. Quality](../class_material/02_environment_sources_first_models.md#L662) | The [original failure exercise](standards/metadata.md#hands-on-5-failure-review) documents the 11- and 13-check milestones. A disposable database with one invalid order status reproduced the test failure and downstream skip. The two Bronze bonus tests passed separately. |
| [Homework](../class_material/02_environment_sources_first_models.md#L751) | Five staging views plus one intermediate view. All five staging keys have both uniqueness and completeness checks. Five relationship tests cover all references to staged parents. Every model column has a description, 61 in total. |

## Local validation

The full build passed **6 models and 20 tests**, with zero warnings, errors or skips. SQLFluff and docs generation passed. The source metadata lookup matched all 14 order columns. For each staging model, reversing the expected renames and date casts and comparing both directions with `EXCEPT ALL` found zero differences across retained fields.

| Staging view | Rows | Interpretation and adaptations |
|---|---:|---|
| `stg_customers` | 1,500 | Use the customer key for joins. Email uniqueness is a course expectation. |
| `stg_orders` | 2,500 | Retain refunded and cancelled orders in the all-status count. Confirm the reporting definition before publishing. |
| `stg_order_items` | 4,315 | Source fields already have suitable numeric types. Renaming the discount makes the observed per-unit math visible without adding a redundant cast. Keep `order_item_id` for the key, including where the [later slide](../class_material/05_practice_building_foundation.md#L63) uses `item_id`. |
| `stg_products` | 1,200 | Prefix price, cost and status to distinguish catalog fields in joins. Cast date-only text to `created_on`. Two products share one SKU. |
| `stg_payments` | 2,125 | Prefix status and amount and retain timestamp precision in `payment_at`. The [Session 7 adaptation](review-later.md) uses `payment_amount`. The staging view exposes only the ten selected fields. Card digits remain in the raw table and tracked Parquet file. |

## What changes when following the slides

- [Decision 001](decisions/001-medallion-folders.md) maps the instructor’s paths to our folders. The original PR used separate Silver staging and intermediate folders. After the December 18 revision, run `dbt build -s bronze` for staging and then `dbt build -s silver` for intermediate models.
- After homework, the original upstream-only build on a fresh database also selects three relationship tests referencing unbuilt views. Run `dbt build --target local -s +int_customer_orders --indirect-selection cautious` for this exercise. It passed 13 checks from raw tables alone. Use the default full build for final validation.
- [Decision 002](decisions/002-documentation-standards.md) explains the additional metadata. The [fork workflow](../README.md#portfolio-git-workflow) introduces a branch and PR earlier than the course. The PR targets the personal fork only.

## Reporting limits

The observed per-unit discount formula fits all 4,315 lines, yet **none of the 2,125 orders with items reconciled to the header subtotal** using either gross or discounted item sums. Keep these measures separate. All 2,125 payments matched their orders on amount, customer and currency in this snapshot. This does not establish revenue recognition.

There were 826 orders dated before registration. Of 2,500 orders, 2,499 had a different customer on the shipping address and 2,499 on the billing address. Resolve these issues before cohort or geographic reporting. The [review tracker](review-later.md) records when to revisit each finding. This review adds no repeated tests or speculative warnings.
