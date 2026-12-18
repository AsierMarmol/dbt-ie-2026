# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **teaching repository** for an Analytics Engineering with dbt course (15 sessions), targeting dbt Analytics Engineering Certification preparation. It uses **BigQuery** as the warehouse (one shared course project, one dataset per student) with an ecommerce dataset (14 source tables as Parquet files in `data/`, loaded into the BigQuery `raw` dataset). DuckDB remains available as an offline `local` target.

The course starts with source declarations in `models/bronze/sources.yml`. Students build models, tests, macros, seeds and snapshots in their own fork, usually from a GitHub Codespace (`.devcontainer/`).

## Git workflow

Work in the personal fork `AsierMarmol/dbt-ie-2026` (`origin`). Use one feature branch per session, make focused commits and open one PR into the fork's `main` after the exercises, homework and checks pass. Review together before merging. Keep unrelated editor changes out of commits. The instructor repository `dgarhdez/dbt-ie-2026` (`upstream`) is for course updates only. Never send solutions there.

## Portfolio workflow

> Document business meaning for humans, structure important context for machines, and automate everything that can be reliably derived from the data and code.

Follow [Decision 002](documentation/decisions/002-documentation-standards.md) and the [metadata standard](documentation/standards/metadata.md). Use CTEs for logical SQL steps. Keep observations separate from confirmed business rules. Minimize AI context by extracting only relevant fields, aggregate evidence and errors. After refreshing dbt docs, use `uv run python scripts/source_context.py raw.orders total_amount` for a focused lookup. Avoid pasting full artifacts or raw customer rows.

Check [Decisions to revisit](documentation/review-later.md) when starting an exercise. If either of us gets ahead of the lesson, say so, explain what can wait and refocus on the current checkpoint. Record the open question, evidence and review trigger there. At that milestone, review it with the user before acting and record the outcome. Keep the current focus up to date.

## Common Commands

```bash
# Environment setup (dependencies in pyproject.toml, Python pinned to >=3.10,<3.13)
bash setup.sh               # One-shot setup (uv, gcloud, Python + dbt packages); Codespaces runs it on create
uv sync                     # Creates .venv/, resolves deps, writes uv.lock
source .venv/bin/activate   # macOS/Linux (Windows: .\.venv\Scripts\Activate.ps1)
# Or skip activation entirely and prefix commands with `uv run`, e.g. `uv run dbt debug`
dbt deps                    # Install dbt packages (from packages.yml)

# Warehouse setup (instructor only, see warehouse_setup/README.md)
uv run python warehouse_setup/load_raw.py --project <project-id>   # Load data/*.parquet into BigQuery `raw`
./warehouse_setup/grant_students.sh <project-id>                   # Grant students from warehouse_setup/students.csv

# Offline DuckDB copy (for the `local` target)
python create_db.py         # Load Parquet files into the `raw` schema of my_database.duckdb

# dbt commands (default target is `local` = DuckDB until the BigQuery project is live, then `dev` = dataset dbt_<GITHUB_USER>)
dbt debug                   # Verify connection
dbt show --inline "select * from {{ source('raw', 'orders') }}" --limit 5   # Day-0 smoke test
dbt run                     # Build all models
dbt run -s bronze           # Build staging views alongside the source declarations
dbt run -s silver           # Build intermediate models after staging
dbt run -s gold             # Build Gold models when present
dbt run -s +mart_orders     # Build mart_orders and all upstream dependencies
dbt run -s model_name       # Build a single model
dbt test                    # Run all tests
dbt test -s model_name      # Test a single model
dbt seed                    # Load seed files
dbt build                   # Run + test + seed + snapshot in DAG order

# SQL linting
sqlfluff lint models/       # Lint SQL files
sqlfluff fix models/        # Auto-fix SQL files

# Slide decks — convert a Marp markdown file to PDF (images in ../img/ are referenced with relative paths)
npx --yes @marp-team/marp-cli class_material/<file>.md --pdf --allow-local-files
# Example: npx --yes @marp-team/marp-cli class_material/01_intro_ae_dbt_structure.md --pdf --allow-local-files

# Diagrams — Mermaid sources live in img/diagrams/*.mmd and render to sibling *.svg files.
./render_diagrams.sh              # re-render every .mmd in img/diagrams/
./render_diagrams.sh layers       # re-render one (matches basename without .mmd)
# Reference in slides as:  ![center w:1100](../img/diagrams/<name>.svg)
# Always re-render diagrams before rebuilding PDFs if the .mmd source changed.
```

## Architecture

Use **Bronze → Silver → Gold** as the agreed folder convention. Follow [Decision 001](documentation/decisions/001-medallion-folders.md) to translate course paths and selectors. Keep the course model names, `ref()` calls and warehouse schemas. Verify folder selections with `dbt ls` because a build can succeed with zero selected models.

The [syllabus](documentation/syllabus_2.md#L480) requires the modeling layers. The [Open-Meteo assignment](assignments/open_meteo_group_project/README.md#L346) allows alternative folders for that project. Check each exercise for mandatory submission paths and honor them for that deliverable. Discuss conflicts before changing the workspace layout.

When course guidance leaves a design choice open, explain the options and trade-offs, recommend one and wait for the user's decision before implementing. Validate agreed departures from course guidance and document the rationale and results in a numbered Markdown record under `documentation/decisions/`.

- **Bronze** (`models/bronze/sources.yml`) declares 14 tables in the BigQuery `raw` dataset or DuckDB `raw` schema.
- **Bronze staging** keeps each `stg_*.sql` and its YAML directly in `models/bronze/` beside `sources.yml`. Use it for single-source renames, casts and exclusions.
- **Silver** (`models/silver/intermediate/`) contains only `int_*` models for joins, window functions and aggregations.
- **Gold** (`models/gold/`) contains `dim_*` dimensions and `mart_*` facts or aggregates.

**Warehouse layout** (one BigQuery project): `raw` (instructor-loaded, read-only for students), `dbt_<github_user>` (each student's dev dataset), `ci_<github_user>` / `prod_<github_user>` (built by GitHub Actions in each fork, session 13).

## Key Conventions

- **SQL style**: lowercase keywords, identifiers, functions, literals (enforced by `.sqlfluff`)
- **Naming**: `stg_[table]`, `int_[descriptive]`, `dim_[entity]`, `mart_[metric]`
- **dbt profile**: located at `profiles.yml` in the project root. dbt 1.5+ finds it automatically when commands are run from the project directory, overriding any global `~/.dbt/profiles.yml`. Targets: `dev`, `ci` and `prod` use the `bigquery` adapter with `method: oauth` (Application Default Credentials); the dataset name is derived from `GITHUB_USER` (set automatically in Codespaces) or `GITHUB_REPOSITORY_OWNER` (GitHub Actions), so students never edit the file. `local` uses `duckdb` with `my_database.duckdb` and is the default target until the BigQuery project is live (flip `target:` to `dev`, and `dialect` in `.sqlfluff` to `bigquery`, in the same commit that sets the project ID). The BigQuery project ID is set once in `profiles.yml`.
- **Packages**: dbt_utils, codegen, dbt_expectations (see `packages.yml`)

## Course Materials

`class_material/` contains 15 session slide decks in Marp markdown format. `documentation/syllabus_2.md` (current syllabus, aligned with dbt Fundamentals cert) and `documentation/certification.md` provide the course outline and certification prep details. `documentation/publishing_strategy.md` (gitignored, instructor-only) describes how the repo is published to students. `notebooks/` has Jupyter notebooks for DuckDB exploration and Python model tutorials.
