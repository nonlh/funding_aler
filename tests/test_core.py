from decimal import Decimal
import unittest

from src.funding import annualized_apr, funding_spread, normalize_to_8h
from src.prediction import estimated_next_funding, linear_weighted_moving_average
from src.spot_basis import calc_entry_basis


class FundingCoreTests(unittest.TestCase):
    def test_normalize_to_8h(self):
        self.assertEqual(
            normalize_to_8h(Decimal("0.0001"), Decimal("4")),
            Decimal("0.0002"),
        )

    def test_signed_spread_and_apr(self):
        spread = funding_spread(Decimal("0.0004"), Decimal("0.0002"))
        self.assertEqual(spread, Decimal("0.0002"))
        self.assertEqual(annualized_apr(spread, Decimal("8")), Decimal("0.2190"))

    def test_executable_basis(self):
        basis = calc_entry_basis(Decimal("100.40"), Decimal("100.00"))
        self.assertEqual(basis, Decimal("0.004"))

    def test_linear_wma_weights_newer_values_more(self):
        result = linear_weighted_moving_average(
            [Decimal("1"), Decimal("2"), Decimal("3")]
        )
        self.assertEqual(result, Decimal("14") / Decimal("6"))

    def test_estimated_next_funding_is_clamped_model(self):
        self.assertEqual(estimated_next_funding(Decimal("0")), Decimal("0.0001"))


if __name__ == "__main__":
    unittest.main()
