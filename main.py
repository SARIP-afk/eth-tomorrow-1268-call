#!/usr/bin/env python3
"""ETH Tomorrow entry: write the forecast text to $MAKEFUN_OUTPUT_DIR/entry.txt.

Pure standard library. The forecast is a single sharp call: a price target
for tomorrow, the flow mechanism behind it, and a checkable invalidation.
"""
import os
from pathlib import Path

ENTRY = """Call: ETH closes tomorrow at $1,268 ($1,255-$1,280), down from ~$1,335.
Thesis: The $70m ETF outflow is tomorrow's sell flow, not yesterday's news: redemptions hit Monday's U.S. session, and no ETF bid exists over the weekend to absorb them. ETH rejected $1,425 and clings to the $1,312 pivot, down 19% this week, so longs trapped at $1,400 defend nothing. Thin Sunday books let a push through $1,284 trip stops toward the $1,243 low; Monday selling pins the close near $1,268.
Invalidation: an hourly close above $1,405 - that reclaims the bounce high and proves spot demand returned.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 600, f"entry.txt must be 1-600 chars, got {len(text)}"
    for part in ("Call:", "Thesis:", "Invalidation:"):
        assert part in text, f"entry.txt is missing its {part} section"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(text)} chars)")


if __name__ == "__main__":
    main()
