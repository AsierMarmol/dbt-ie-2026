# Decisions to revisit

At the start of an exercise, check for a matching trigger. Discuss only the relevant question. Once resolved, replace the question with the outcome and its reason or a link to the decision record.

**Current focus** — [Session 2](session-02-review.md) is complete. Use the [updated folder map](decisions/001-medallion-folders.md) for future exercises. Bronze includes source declarations and staging views. Silver contains only intermediate models.

**Hands-on 5 outcome** — [Quality checks and failure review](standards/metadata.md#data-tests-and-severity). The final local build passed 3 models and 10 tests. No warnings were configured.

**Hands-on 4 outcome** — [Customer order counts](../models/silver/intermediate/int_customer_orders.sql) matched a direct count from raw orders for all 1,500 customers, including 324 with zero orders. Only 250 precomputed customer totals agreed. Use the derived count for all orders across statuses. Revisit revenue separately.

| When to revisit | What we know and what to decide |
|---|---|
| [Session 7 payment example](../class_material/07_jinja_macros_packages.md#L100) | Use `sum(case when payment_method = '{{ method }}' then payment_amount end) as {{ method }}_total`. The source has no `amount_cents` column. Do not divide existing amounts by 100. |
| Before comparing timestamps across systems | Confirm source time zones for `ordered_at` and `payment_at`. Casting text preserves the clock time in DuckDB but does not establish UTC. |
| Session 11 or a confirmed need for payment details | Defer the separate payment details model (Option B). Keep `card_last_four` out of `stg_payments`. Before implementation, identify the business use and authorized roles, review access to raw payments and the tracked Parquet copy, and verify that unauthorized users cannot read the digits. A separate view alone cannot enforce this. |
| Before expanding customer access | Review which roles need customer contact fields and how access is enforced. |
| When adding a foreign key or revisiting guest checkout | A relationship check ignores nulls. Confirm whether the reference is mandatory before adding a blocking null check. Apply the same reasoning to missing statuses and segments. |
| Before product reporting or joining by SKU | Two differently named products share one SKU in the Session 2 snapshot. Use product_id for joins. Confirm whether SKU reuse is allowed before enforcing uniqueness. |
| Before using customer email for identity | The exercise treats duplicate emails as errors. Confirm whether shared accounts or addresses are valid before applying this rule in production. |
| When an ingestion schedule exists | Agree on an arrival timestamp and acceptable delay before setting source freshness warning and error thresholds. Order placement time alone cannot establish load time. |
| When learning custom tests or changing the customer join | Recheck that every customer survives, including those with zero orders, and counts match an independent aggregation of order records. These checks passed manually. Use the [four testing questions](standards/metadata.md#data-tests-and-severity) to decide which risks need automation. |
| When transformation logic becomes conditional | Consider unit tests for edge cases and custom data tests for confirmed cross-column rules. Check dbt and adapter support first. |
| When a discrepancy recurs or has a business impact | Review severity, owner and response. Consider a warning for tolerable, actionable drift. Add a blocking reconciliation only when definitions and scope match. |
| Session 11 governance and Session 13 CI | [Decision 003](decisions/003-schema-evolution.md) keeps staging outputs explicit. Review required fields and types first, then decide how to detect source changes, including Parquet updates that existing DuckDB tables can miss. |
| When introducing GitHub Actions | Automate the validated build and decide how warnings should affect PRs. Keep sensitive failure rows out of logs. |
| [Item revenue and reconciliation](intermediate_model_logic_brief.md#L223) | In the Session 2 DuckDB snapshot, all 4,315 line totals matched `quantity * (unit_price - unit_discount_amount)` within half a cent. The staging model renames the raw `discount_amount` without changing its value. Subtracting the discount once per line failed for 687 rows. Verify the per-unit interpretation before enforcing it. |
| Before comparing items with order subtotals | For all 2,125 orders with items, summed line totals differed from the header subtotal by more than half a cent. Gross amounts also differed. The other 375 orders had no items. Confirm scope and definitions before setting reconciliation thresholds. Keep the two amounts separate. |
| Before customer cohort or acquisition reporting | 826 of 2,500 orders had `cast(ordered_at as date) < registered_on`. Investigate guest purchases, registration semantics and source history before treating this as an error. |
| Before publishing an order count in Gold or on a dashboard | [Silver order_count](../models/silver/intermediate/int_customer_orders.yml) counts all recorded orders. Confirm the reporting question, included statuses and time period before adopting it as a KPI. Investigate whether a different definition explains the source discrepancy. |
| Before using addresses for customer analysis | [Decision 002](decisions/002-documentation-standards.md) records customer mismatches for 2,499 of 2,500 orders for each address field. Verify what the IDs mean before deciding whether the join supports the analysis. |
| [Monthly revenue](mart_models_business_questions_brief.md#L157) | Recorded totals include tax and shipping in the current data. Review the brief, status filters, refunds, currency and grain before choosing a revenue definition. |
| When switching to BigQuery | Recheck source types and the metadata lookup on the new target. [Decision 001](decisions/001-medallion-folders.md) covers folders only. Revisit physical schemas only if a requirement calls for them. |
| [Session 9, testing and documentation](../class_material/09_testing_docs_exposures.md) | Review whether our existing metadata and lookup have helped. Add a glossary or automation only for demonstrated repetition or errors. |
| [Session 11, governance](../class_material/11_governance_contracts_versions.md) | Review which keys and definitions have enough evidence to enforce through tests or contracts. |
