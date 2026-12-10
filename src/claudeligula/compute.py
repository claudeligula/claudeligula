from __future__ import annotations

from claudeligula.config import Settings
from claudeligula.types import ComputeSpend


class Compute:
    """Meters model spend. Calypso pays; the loop stops when the budget is gone."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.spent_usd = 0.0

    def remaining(self) -> float:
        return max(0.0, self.settings.COMPUTE_BUDGET_USD - self.spent_usd)

    def record(self, spend: ComputeSpend) -> None:
        self.spent_usd += spend.usd
        if self.spent_usd > self.settings.COMPUTE_BUDGET_USD:
            raise RuntimeError("compute budget exhausted")

    def can_run(self) -> bool:
        return self.remaining() > 0.01
