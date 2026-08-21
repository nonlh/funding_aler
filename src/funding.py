from __future__ import annotations

from decimal import Decimal

HOURS_PER_DAY = Decimal("24")
EIGHT_HOURS = Decimal("8")
DAYS_PER_YEAR = Decimal("365")


def _require_positive_interval(interval_hours: Decimal) -> None:
    if interval_hours <= 0:
        raise ValueError("interval_hours must be positive")


def annualized_apr(funding_rate: Decimal, interval_hours: Decimal) -> Decimal:
    """Annualize a funding rate observed over ``interval_hours``."""
    _require_positive_interval(interval_hours)
    return funding_rate * (HOURS_PER_DAY / interval_hours) * DAYS_PER_YEAR


def normalize_to_8h(funding_rate: Decimal, interval_hours: Decimal) -> Decimal:
    """Convert a venue funding rate to an 8-hour equivalent."""
    _require_positive_interval(interval_hours)
    return funding_rate * EIGHT_HOURS / interval_hours


def funding_spread(rate_a_8h: Decimal, rate_b_8h: Decimal) -> Decimal:
    """Signed spread between two already-normalized 8-hour funding rates."""
    return rate_a_8h - rate_b_8h


def mean_funding(history: list[Decimal], window: int) -> Decimal:
    """Simple rolling mean over the last ``window`` observations."""
    if window < 1:
        raise ValueError("window must be >= 1")
    if not history:
        return Decimal("0")
    tail = history[-window:]
    return sum(tail, start=Decimal("0")) / Decimal(len(tail))
