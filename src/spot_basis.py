from __future__ import annotations

from decimal import Decimal


def calc_entry_basis(perp_bid: Decimal, spot_ask: Decimal) -> Decimal:
    """Executable entry basis for long spot + short perpetual.

    The spot leg is bought at the ask and the perp leg is sold at the bid.
    """
    if spot_ask <= 0:
        raise ValueError("spot_ask must be positive")
    return (perp_bid - spot_ask) / spot_ask
