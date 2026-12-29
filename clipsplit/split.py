"""Exact revenue-split arithmetic in stroops (1 XLM = 10^7 stroops).

Floats never touch money here: percentages are parsed as Decimal and every
payout is an integer number of stroops. Rounding remainder goes to the
first payee (conventionally the creator) so payouts always sum exactly
to the total.
"""
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation

STROOPS_PER_XLM = 10_000_000


@dataclass(frozen=True)
class Payee:
    name: str
    address: str  # Stellar public key, G...
    percent: Decimal


@dataclass(frozen=True)
class Payout:
    name: str
    address: str
    percent: Decimal
    stroops: int

    @property
    def xlm(self) -> str:
        return f"{Decimal(self.stroops) / STROOPS_PER_XLM:.7f}".rstrip("0").rstrip(".")


def parse_percent(value) -> Decimal:
    try:
        pct = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(f"invalid percentage: {value!r}") from exc
    if pct <= 0 or pct > 100:
        raise ValueError(f"percentage must be in (0, 100], got {pct}")
    return pct


def validate_payees(payees: list[Payee]) -> None:
    if not payees:
        raise ValueError("at least one payee is required")
    if len(payees) > 100:
        raise ValueError("Stellar transactions support at most 100 operations")
    total = sum(p.percent for p in payees)
    if total != Decimal(100):
        raise ValueError(f"percentages must sum to exactly 100, got {total}")
    seen = set()
    for p in payees:
        if not (p.address.startswith("G") and len(p.address) == 56):
            raise ValueError(f"{p.name}: not a Stellar public key: {p.address!r}")
        if p.address in seen:
            raise ValueError(f"duplicate payee address: {p.address}")
        seen.add(p.address)


def compute_payouts(total_xlm, payees: list[Payee]) -> list[Payout]:
    """Split `total_xlm` across payees; result sums exactly to the total."""
    validate_payees(payees)
    total = Decimal(str(total_xlm))
    if total <= 0:
        raise ValueError("total amount must be positive")
    total_stroops = int((total * STROOPS_PER_XLM).to_integral_value())
    if total_stroops == 0:
        raise ValueError("total amount is below one stroop")

    payouts: list[Payout] = []
    allocated = 0
    for p in payees:
        stroops = int(total_stroops * p.percent / Decimal(100))  # floor
        payouts.append(Payout(p.name, p.address, p.percent, stroops))
        allocated += stroops
    remainder = total_stroops - allocated
    if remainder:
        first = payouts[0]
        payouts[0] = Payout(first.name, first.address, first.percent,
                             first.stroops + remainder)
    if any(p.stroops <= 0 for p in payouts):
        raise ValueError("total too small: a payee would receive zero stroops")
    assert sum(p.stroops for p in payouts) == total_stroops
    return payouts
