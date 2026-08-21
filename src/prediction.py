from __future__ import annotations

from decimal import Decimal
from typing import Sequence

DEFAULT_INTEREST_RATE = Decimal("0.0001")
DEFAULT_LOWER_BOUND = Decimal("-0.0005")
DEFAULT_UPPER_BOUND = Decimal("0.0005")


def weighted_average(values: Sequence[Decimal], weights: Sequence[Decimal]) -> Decimal:
    if len(values) != len(weights):
        raise ValueError("values and weights must have the same length")
    if not values:
        return Decimal("0")
    weight_sum = sum(weights, start=Decimal("0"))
    if weight_sum == 0:
        raise ValueError("sum(weights) must be non-zero")
    return sum((v * w for v, w in zip(values, weights, strict=True)), start=Decimal("0")) / weight_sum


def linear_weighted_moving_average(values: Sequence[Decimal] | None) -> Decimal:
    """Linear WMA with larger weights on newer observations."""
    if not values:
        return Decimal("0")
    weights = [Decimal(i) for i in range(1, len(values) + 1)]
    return weighted_average(values, weights)


def moving_average(values: Sequence[Decimal] | None) -> Decimal:
    if not values:
        return Decimal("0")
    return sum(values, start=Decimal("0")) / Decimal(len(values))


def estimated_next_funding(
    premium_avg: Decimal,
    *,
    lower_bound: Decimal = DEFAULT_LOWER_BOUND,
    upper_bound: Decimal = DEFAULT_UPPER_BOUND,
) -> Decimal:
    """Simple model estimate, not an exchange guarantee."""
    if lower_bound > upper_bound:
        raise ValueError("lower_bound must be <= upper_bound")
    delta = DEFAULT_INTEREST_RATE - premium_avg
    adjustment = min(max(delta, lower_bound), upper_bound)
    return premium_avg + adjustment


def premium_trend(short_window: Sequence[Decimal] | None, long_window: Sequence[Decimal] | None) -> Decimal:
    """Short-window SMA minus long-window SMA."""
    if not short_window or not long_window:
        return Decimal("0")
    return moving_average(short_window) - moving_average(long_window)
