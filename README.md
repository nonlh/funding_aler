# Funding Alert Research

A curated research snapshot for monitoring cross-exchange funding-rate and spot/perpetual basis opportunities.

The original working repository is private. This repository contains selected core logic that is safe to share publicly: funding normalization, simple prediction helpers, executable basis calculations, and small tests.

This is **not** a trading bot. It does not place orders, manage positions, store exchange API keys, or execute trades.

## Research focus

- Normalize funding rates with different settlement intervals to a common 8-hour basis.
- Compare funding across venues and annualize the resulting spread.
- Use short- and long-window premium data as a simple research signal for the next funding cycle.
- Calculate an executable spot/perp entry basis using `spot ask` and `perp bid`, rather than midpoint prices.
- Keep the research logic explicit and auditable.

## What is included

```text
src/
  funding.py       # funding normalization, spread and APR helpers
  prediction.py    # premium averages and simple next-funding estimates
  spot_basis.py    # executable spot/perp basis calculation

tests/
  test_core.py     # small deterministic tests
```

The full private project additionally contains exchange-specific API clients, asynchronous orchestration, persistence, Telegram alerts, larger test coverage, and runtime monitoring code. Those parts are intentionally not mirrored here.

## Quick start

Python 3.11+ is recommended.

```bash
python -m unittest discover -s tests -v
```

No exchange credentials are required for the code in this public snapshot.

## Example

```python
from decimal import Decimal
from src.funding import normalize_to_8h, funding_spread, annualized_apr
from src.spot_basis import calc_entry_basis

binance = normalize_to_8h(Decimal("0.0004"), Decimal("8"))
okx = normalize_to_8h(Decimal("0.0001"), Decimal("4"))
spread = funding_spread(binance, okx)
apr = annualized_apr(abs(spread), Decimal("8"))

basis = calc_entry_basis(
    perp_bid=Decimal("100.40"),
    spot_ask=Decimal("100.00"),
)
```

## Limitations

This repository is a research artifact, not a production trading system. It does not model order-book depth, account-specific fees, transfers, borrow constraints, liquidation risk, or real execution slippage. Any signal produced from these helpers requires independent validation.

## Development note

The broader project was developed iteratively with substantial AI coding assistance. The value of this snapshot is the research workflow and the explicit, inspectable logic rather than a claim of solo production engineering.
