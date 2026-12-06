"""Entry point: python -m data_generator.generate"""

import argparse
from datetime import datetime, timezone
from pathlib import Path

from .config import GeneratorConfig
from .tables.customers import build_customers
from .tables.plans import build_plans

def parse_date(text: str) -> datetime:
    return datetime.fromisoformat(text).replace(tzinfo=timezone.utc)

def parse_args() -> GeneratorConfig:
    defaults = GeneratorConfig()
    parser = argparse.ArgumentParser(description="Generate synthetic UpCloud source data.")
    parser.add_argument("--seed", type=int, default=defaults.seed)
    parser.add_argument("--customers", type=int, default=defaults.n_customers)
    parser.add_argument("--start", type=parse_date, default=defaults.start, help="YYYY-MM-DD (inclusive)")
    parser.add_argument("--end", type=parse_date, default=defaults.end, help="YYYY-MM-DD (exclusive)")
    parser.add_argument("--output", type=Path, default=defaults.output_dir)
    args = parser.parse_args()
    return GeneratorConfig(
        seed=args.seed, n_customers=args.customers, start=args.start, end=args.end, output_dir=args.output,
    )

def write_csv(df, path: Path) -> None:
    # "\n" line endings on every operation system, so files are identical everywhere.
    df.to_csv(path, index=False, encoding="utf-8", lineterminator="\n")
    print(f"wrote {path} ({len(df):,} rows)")

def main() -> None:
    cfg = parse_args()
    cfg.output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(build_plans(), cfg.output_dir / "plans.csv")
    write_csv(build_customers(cfg), cfg.output_dir / "customers.csv")

if __name__ == "__main__":
    main()
