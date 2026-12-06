"""Helpers that make randomness reproducible."""
import random
import uuid
from datetime import datetime


def make_rng(seed: int, name: str) -> random.Random:
    """One independent random generator per table.

    A string seed is hashed deterministically by Python, so the same
    (seed, name) pair always produces the same sequence. Giving each table
    its own generator means changing one table does not reshuffle the others.
    """
    return random.Random(f"{seed}-{name}")


def make_uuid(rng: random.Random) -> str:
    """A valid version-4 UUID built from our seeded generator.

    uuid.uuid4() cannot be seeded, so we build the UUID from random bits
    that we control.
    """
    return str(uuid.UUID(int=rng.getrandbits(128), version=4))


def iso_z(moment: datetime) -> str:
    """Format a UTC datetime as ISO 8601 with a Z suffix (our convention)."""
    return moment.strftime("%Y-%m-%dT%H:%M:%SZ")