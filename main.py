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


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    assert "AI stocks" in ENTRY and "Bitcoin" in ENTRY
    assert "12 months" in ENTRY and "outperform" in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"chars={len(ENTRY)}")


if __name__ == "__main__":
    main()
