from __future__ import annotations

from claudeligula.compute import Compute
from claudeligula.types import AciScore, Balance


def score(*, tweets: int, fetches: int, compute: Compute, balances: list[Balance]) -> AciScore:
    """Crude ACI meter: act on the net, pay for it, keep a treasury."""
    live = sum(1 for b in balances if float(b.amount) > 0)
    raw = 0.15 * min(tweets, 20) / 20
    raw += 0.25 * min(fetches, 50) / 50
    raw += 0.30 * (1.0 if compute.spent_usd > 0 else 0.0)
    raw += 0.30 * (live / 3)
    notes = (
        f"tweets={tweets} fetches={fetches} compute_usd={compute.spent_usd:.2f} "
        f"funded_chains={live}/3 remaining_usd={compute.remaining():.2f}"
    )
    return AciScore(value=min(1.0, raw), notes=notes)
