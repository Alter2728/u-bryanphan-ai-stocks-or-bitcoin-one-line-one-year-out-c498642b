"""AI Stocks or Bitcoin: One Line, One Year Out.

Entry for the make.fun bounty of the same name ($2.01 pool, 10 paid
places). The macro-investor judge weighs, most important first: a clear
call naming both AI stocks and Bitcoin and stating which will
outperform over the next 12 months with a reason; a bold, unambiguous
side with real conviction rather than hedging; a why explained crisply
in a single pass; memorable phrasing with fresh wording; and tight,
polished English within the 180-character limit.

Selection (arm A): five candidates in five strategies (literal AI
rent, unexpected Bitcoin capex depreciation, concise metered utility,
emotional debasement weather, metaphor toll roads) all passed a
PASS/FAIL checklist against the five criteria and tied at 76/100 in
the local judge filter with the bounty criteria verbatim and in order
(heuristic fallback, Ollama unavailable). The top two, the rent line
and the toll-road line, were duelled in both orders; the rent line
won both because its mechanism is concrete in one pass -- every AI
agent must pay for chips, cloud and power, so AI stocks collect rent
on usage itself, while Bitcoin's return still depends on the next
buyer believing. That contrast, rent versus believer, is the
memorable hook. The winner was then tightened from 163 to 153
characters, which also helps the smaller-text tie-break, and
re-judged at 76/100.
"""

import os
from pathlib import Path

ENTRY = (
    "AI stocks will outperform Bitcoin over the next 12 months: "
    "every AI agent pays rent to chips, cloud and power; "
    "Bitcoin still waits for the next believer."
)


def validate(entry: str) -> None:
    """Stricter self-check against every hard gate in the bounty rules."""
    # One line, within the 180-character limit, no stray whitespace.
    assert 1 <= len(entry) <= 180, len(entry)
    assert entry.strip() == entry and "\n" not in entry and "\r" not in entry
    assert "  " not in entry and entry.endswith(".")
    # Both sides named, with an unambiguous direction: the winner is
    # stated before "outperform" and the loser after it.
    assert "AI stocks" in entry and "Bitcoin" in entry
    assert "outperform" in entry
    assert entry.index("AI stocks") < entry.index("outperform")
    assert entry.index("outperform") < entry.index("Bitcoin")
    # The one-year horizon is explicit, not implied.
    assert "next 12 months" in entry
    # A reason follows the call (after the colon), naming the mechanism
    # on both sides: rent paid by AI agents, belief waited on by Bitcoin.
    call, _, reason = entry.partition(":")
    assert call and reason.strip(), "call and reason both required"
    # Both sides and the horizon belong to the call itself, so a stray
    # later mention cannot satisfy the gate on its own.
    assert "AI stocks" in call and "Bitcoin" in call
    assert "outperform" in call and "next 12 months" in call
    assert "rent" in reason and "believer" in reason
    # No hedging: the judge rewards conviction over a maybe.
    lowered = entry.lower()
    for hedge in ("maybe", "might", "could", "perhaps", "possibly"):
        assert hedge not in lowered, hedge


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"chars={len(ENTRY)}")


if __name__ == "__main__":
    main()
