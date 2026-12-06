"""Sentinel timestamp test: can 9999-01-01 survive pandas -> Parquet -> pandas?"""
from pathlib import Path

import pandas as pd
import pyarrow.parquet as pq

OUT =Path("data") / "scratch"
OUT.mkdir(parents=True, exist_ok=True)
path = OUT / "sentinel_test.parquet"

df = pd.DataFrame(
    {
        "subscription_id": ["a", "b"],
        "started_at": ["2026-03-14T09:30:00z", "2026-03-14T10:00:00z"],
        "ended_at": ["9999-01-01T00:00:00Z", "2026-04-01T00:00:00Z"],
    }
)

for col in ["started_at", "ended_at"]:
    df[col] = pd.to_datetime(df[col], utc=True)

print("-- dtypes in pandas (before writing) ---")
print(df.dtypes)

df.to_parquet(path, index=False)

print("\n--- schema stored inside the Parquet file ---")
print(pq.read_schema(path))

back = pd.read_parquet(path)
print("\n--- dtypes after reading back ---")
print(back.dtypes)
print(back)
print("\nRound trip identical:", df.equals(back))