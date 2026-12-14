"""Check one documented source and optionally print context for a column."""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_source(artifact, key):
    path = ROOT / "target" / f"{artifact}.json"
    if not path.exists():
        raise SystemExit("Run dbt docs generate --target local first.")
    source = json.loads(path.read_text())["sources"].get(key)
    if not source:
        raise SystemExit(f"{key} missing in {artifact}. Check the name and regenerate docs.")
    return source


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="Source and table, e.g. raw.orders")
    parser.add_argument("column", nargs="?")
    args = parser.parse_args()
    key = f"source.dbt_ie.{args.source}"
    source = load_source("manifest", key)
    physical = load_source("catalog", key)["columns"]
    columns = source["columns"]
    meta = source["meta"]
    errors = []
    if not source["description"].strip() or not meta.get("grain"):
        errors.append("Missing table description or grain")
    for name in meta.get("primary_key", []):
        if name not in physical:
            errors.append(f"Unknown key column {name}")
    for name in sorted(physical.keys() ^ columns.keys()):
        errors.append(f"{name} missing from {'manifest' if name in physical else 'catalog'}")
    for name, column in columns.items():
        if not column["description"].strip():
            errors.append(f"{name} needs a description")
        if column["meta"].get("semantic_type") == "monetary_amount":
            currency = column["meta"].get("currency_column")
            if columns.get(currency, {}).get("meta", {}).get("semantic_type") != "currency_code":
                errors.append(f"{name} needs a valid currency_column")
    if errors:
        raise SystemExit("\n".join(errors))
    if not args.column:
        print(f"{args.source}: {len(columns)} documented columns match the catalog.")
        return
    if args.column not in columns:
        parser.error(f"Unknown column {args.column}")
    column = columns[args.column]
    print(args.source, source["description"].strip())
    print(args.column, physical[args.column]["type"], column["description"].strip())
    print(json.dumps(column["meta"]))


if __name__ == "__main__":
    main()
