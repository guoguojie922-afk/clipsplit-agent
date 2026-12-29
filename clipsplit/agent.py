"""Natural-language instruction parsing for the ClipSplit agent.

The agent understands instructions a creator would actually give an AI
assistant, e.g.:

    split 120 XLM for video douyin-2026-12-24: creator 50%, editor 30%, camera 20%

It returns a structured SplitPlan. Parsing is deterministic (regex +
Decimal) so the same instruction always produces the same plan — an
assistant that moves money must never improvise numbers. An LLM front-end
can sit in front of this parser, but the plan it produces is validated
here before anything is signed.
"""
import re
from dataclasses import dataclass
from decimal import Decimal

from .split import Payee, parse_percent

_INSTRUCTION = re.compile(
    r"split\s+(?P<total>[\d]+(?:\.\d+)?)\s*XLM\s+for\s+(?:video\s+)?(?P<video>[\w\-:.]+)\s*:\s*(?P<shares>.+)",
    re.IGNORECASE,
)
_SHARE = re.compile(r"(?P<name>[A-Za-z][\w\- ]*?)\s+(?P<pct>[\d]+(?:\.\d+)?)\s*%")


@dataclass(frozen=True)
class SplitPlan:
    total_xlm: Decimal
    video_id: str
    shares: tuple[tuple[str, Decimal], ...]  # (role name, percent)

    def memo(self) -> str:
        # Stellar text memos are capped at 28 bytes.
        return f"clipsplit:{self.video_id}"[:28]

    def bind(self, address_book: dict[str, str]) -> list[Payee]:
        """Resolve role names to wallet addresses from the creator's book."""
        payees = []
        for name, pct in self.shares:
            key = name.strip().lower()
            if key not in address_book:
                raise ValueError(
                    f"no wallet on file for '{name}'. Known roles: "
                    + ", ".join(sorted(address_book))
                )
            payees.append(Payee(name.strip(), address_book[key], pct))
        return payees


def parse_instruction(text: str) -> SplitPlan:
    m = _INSTRUCTION.search(text.strip())
    if not m:
        raise ValueError(
            "could not parse instruction. Expected e.g. "
            "'split 120 XLM for video my-video-1: creator 50%, editor 30%, camera 20%'"
        )
    shares = tuple(
        (s.group("name").strip(), parse_percent(s.group("pct")))
        for s in _SHARE.finditer(m.group("shares"))
    )
    if not shares:
        raise ValueError("no 'name NN%' shares found in instruction")
    total_pct = sum(p for _, p in shares)
    if total_pct != Decimal(100):
        raise ValueError(f"shares must sum to 100%, got {total_pct}%")
    return SplitPlan(Decimal(m.group("total")), m.group("video"), shares)
