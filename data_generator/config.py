"""Settings shared by every generator step."""

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

@dataclass(frozen=True)
class GeneratorConfig:
    seed: int = 42
    n_customers: int = 10_000
    # Time window: start-inclusive, end-exclusive (samae rule as the data model)
    start: datetime = datetime(2024, 11, 1, tzinfo=timezone.utc)
    end: datetime = datetime(2026, 11, 1, tzinfo=timezone.utc)
    output_dir: Path = Path("data/raw")


