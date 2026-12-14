# Decisions to revisit

At the start of an exercise, check for a matching trigger. Discuss only the relevant question. Once resolved, replace the question with the outcome and its reason or a link to the decision record.

**Current focus** — [Session 2, Hands-on 5](../class_material/02_environment_sources_first_models.md#L664). Add tests for both staging models and inspect how a failed test affects downstream builds.

**Hands-on 4 outcome** — [Customer order counts](../models/silver/intermediate/int_customer_orders.sql) matched a direct count from raw orders for all 1,500 customers, including 324 with zero orders. Only 250 precomputed customer totals agreed. Use the derived count for all orders across statuses. Revisit revenue separately.

| When to revisit | What we know and what to decide |
|---|---|
| [Hands-on 5](../class_material/02_environment_sources_first_models.md#L664) | The slide specifies staging tests. After the required checkpoint, decide whether to add the optional uniqueness and null checks on `raw.orders.order_id`. |
| Before using addresses for customer analysis | [Decision 002](decisions/002-documentation-standards.md) records customer mismatches for 2,499 of 2,500 orders for each address field. Verify what the IDs mean before deciding whether the join supports the analysis. |
| [Monthly revenue](mart_models_business_questions_brief.md#L157) | Recorded totals include tax and shipping in the current data. Review the brief, status filters, refunds, currency and grain before choosing a revenue definition. |
| When switching to BigQuery | Recheck source types and the metadata lookup on the new target. [Decision 001](decisions/001-medallion-folders.md) covers folders only. Revisit physical schemas only if a requirement calls for them. |
| [Session 9, testing and documentation](../class_material/09_testing_docs_exposures.md) | Review whether our existing metadata and lookup have helped. Add a glossary or automation only for demonstrated repetition or errors. |
| [Session 11, governance](../class_material/11_governance_contracts_versions.md) | Review which keys and definitions have enough evidence to enforce through tests or contracts. |
