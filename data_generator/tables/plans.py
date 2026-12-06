"""Reference table: plans and their price versions (copy of the data model)."""
from decimal import Decimal
import pandas as pd

LAUNCH = "2024-11-01T00:00:00Z"
PRICE_CHANGE = "2026-01-01T00:00:00Z"
OPEN_END = "9999-01-01T00:00:00Z"

TARGETS = {
    "Free": "Individuals trying the product",
    "Bronce": "Small teams",
    "Silver": "Growing teams needing automation",
    "Gold": "Larger teams needing admin and security features",
}

# plan_id, plan_name, price_eur, billing_cycle, valid_from, valid_to
_Rows = [
    ("p001", "Free", "0.00", "monthly", LAUNCH, OPEN_END),
    ("p002", "Bronze", "25.00", "monthly", LAUNCH, OPEN_END),
    ("p003", "Silver", "64.00", "monthly", LAUNCH, PRICE_CHANGE),
    ("p004", "Gold", "120.00", "monthly", LAUNCH, PRICE_CHANGE),
    ("p005", "Bronze", "250.00", "annual", LAUNCH, OPEN_END),
    ("p006", "Silver", "640.00", "annual", LAUNCH, PRICE_CHANGE),
    ("p007", "Gold", "1200.00", "annual", LAUNCH, PRICE_CHANGE),
    ("p008", "Silver", "80.00", "monthly", PRICE_CHANGE, OPEN_END),
    ("p009", "Gold", "150.00", "monthly", PRICE_CHANGE, OPEN_END),
    ("p010", "Silver", "800.00", "annual", PRICE_CHANGE, OPEN_END),
    ("p011", "Gold", "1500.00", "annual", PRICE_CHANGE, OPEN_END),
]

def build_plans() -> pd.DataFrame:
    columns = ["plan_id", "plan_name", "price_eur", "billing_cycle", "valid_from", "valid_to"]
    df = pd.DataFrame(_Rows, columns =columns)
    #Decimal keeps money exact (no binary floating-point approximation).
    df["price_eur"] = df["price_eur"].map(Decimal)
    df.insert(4, "target_customer", df["plan_name"].map(TARGETS))
    return df
