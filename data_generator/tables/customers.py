"""Customers: one row per customer workspace (base columns only).

current_plan_id and updated_at are added later, once subscriptions exist,
because they are derived from them."""

from datetime import timedelta

import pandas as pd
from faker import Faker

from ..config import GeneratorConfig
from ..ids import iso_z, make_rng, make_uuid

# country_code -> (Faker locale, sampling weight)
COUNTRIES = {
    "DE": ("de_DE", 0.30),
    "FR": ("fr_FR", 0.15),
    "GB": ("en_GB", 0.15),
    "NL": ("nl_NL", 0.10),
    "ES": ("es_ES", 0.10),
    "IT": ("it_IT", 0.08),
    "PL": ("pl_PL", 0.06),
    "SE": ("sv_SE", 0.06),
}
INDUSTRIES = {
    "software": 0.30, "agency" : 0.20, "consulting": 0.15,
    "ecommerce": 0.15, "education": 0.10, "manufacturing": 0.10,
}
CHANNELS = {
    "organic_search": 0.40, "paid_ads": 0.30, "referral": 0.15, "partnership": 0.15,
}


def build_customers(cfg: GeneratorConfig) -> pd.DataFrame:
    rng = make_rng(cfg.seed, "customers")

    # One seeded Faker per country so companu names look local.
    fakers = {}
    for code, (locale, _) in COUNTRIES.items():
        fake = Faker(locale)
        fake.seed_instance(f"{cfg.seed}-faker-{code}")
        fakers[code] = fake

    span = (cfg.end - cfg.start).total_seconds()
    rows = []
    for _ in range(cfg.n_customers):
        country = rng.choices(list(COUNTRIES), weights=[w for _, w in COUNTRIES.values()])[0]
        # Triangular distribution: signups grow over time (density rises linearly to the end).
        offset = rng.triangular(0, span, span)
        signup = cfg.start + timedelta(seconds=int(offset))
        team_size = int(min(50, max(5, rng.lognormvariate(2.6, 0.5))))
        rows.append(
            {
                "customer_id": make_uuid(rng),
                "workspace_name": fakers[country].company(),
                "country_code": country,
                "industry": rng.choices(list(INDUSTRIES), weights=list(INDUSTRIES.values()))[0],
                "team_size": team_size,
                "acquisition_channel": rng.choices(list(CHANNELS), weights=list(CHANNELS.values()))[0],
                "signup_at": iso_z(signup),
            }
        )
    df = pd.DataFrame(rows)
    return df.sort_values("signup_at").reset_index(drop=True)



