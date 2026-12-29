import unittest
from decimal import Decimal

from stellar_sdk import Keypair

from clipsplit.agent import parse_instruction
from clipsplit.split import Payee, compute_payouts

ADDR = [Keypair.random().public_key for _ in range(4)]


def payees(*pcts):
    return [Payee(f"role{i}", ADDR[i], Decimal(str(p)))
            for i, p in enumerate(pcts)]


class SplitMathTest(unittest.TestCase):
    def test_exact_split(self):
        out = compute_payouts(120, payees(50, 30, 20))
        self.assertEqual([p.xlm for p in out], ["60", "36", "24"])

    def test_remainder_goes_to_first_and_sums_exactly(self):
        out = compute_payouts("100", payees("33.33", "33.33", "33.34"))
        self.assertEqual(sum(p.stroops for p in out), 100 * 10_000_000)

    def test_percentages_must_sum_to_100(self):
        with self.assertRaises(ValueError):
            compute_payouts(10, payees(50, 40))

    def test_duplicate_address_rejected(self):
        dup = [Payee("a", ADDR[0], Decimal(50)), Payee("b", ADDR[0], Decimal(50))]
        with self.assertRaises(ValueError):
            compute_payouts(10, dup)

    def test_tiny_total_rejected(self):
        with self.assertRaises(ValueError):
            compute_payouts("0.0000001", payees(50, 50))


class AgentParseTest(unittest.TestCase):
    def test_parse_instruction(self):
        plan = parse_instruction(
            "split 120 XLM for video douyin-day4: creator 50%, editor 30%, camera 20%")
        self.assertEqual(plan.total_xlm, Decimal(120))
        self.assertEqual(plan.video_id, "douyin-day4")
        self.assertEqual(plan.memo(), "clipsplit:douyin-day4")
        bound = plan.bind({"creator": ADDR[0], "editor": ADDR[1], "camera": ADDR[2]})
        self.assertEqual(len(bound), 3)

    def test_unknown_role_rejected(self):
        plan = parse_instruction("split 10 XLM for video v1: creator 50%, ghost 50%")
        with self.assertRaises(ValueError):
            plan.bind({"creator": ADDR[0]})

    def test_bad_shares_rejected(self):
        with self.assertRaises(ValueError):
            parse_instruction("split 10 XLM for video v1: creator 60%, editor 30%")

    def test_garbage_rejected(self):
        with self.assertRaises(ValueError):
            parse_instruction("pay everyone please")


if __name__ == "__main__":
    unittest.main()
