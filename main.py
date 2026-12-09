#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — entry.

Writes the tournament-winning call (146 chars, 2 sentences) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Static text only: no network, no LLM at runtime.
"""

import os
import re

CALL = (
    "ETH closes lower tomorrow as a hot US CPI print reverses the "
    "post-FOMC bounce and unwinds leveraged longs. Invalidated on a "
    "1h close above $1,541."
)

# Hard gates from RULES.txt + the judge brief. Fail loudly instead of
# silently writing an entry the sealed scorer would refuse.
BANNED = [
    "may", "might", "could", "likely", "unlikely", "perhaps",
    "possibly", "around", "roughly", "near", "zone", "range",
    "unless", "if", "target", "take profit", "tp",
]


def check(call: str) -> None:
    assert 1 <= len(call) <= 240, f"length {len(call)} outside 1-240"
    assert call.isascii(), "non-ASCII characters present"
    sentences = [s for s in re.split(r"\.\s+", call.strip()) if s]
    assert 1 <= len(sentences) <= 2, f"{len(sentences)} sentences, need 1-2"
    words = re.findall(r"[a-z']+", call.lower())
    bad = sorted(set(w for w in BANNED if w in words))
    assert not bad, f"blacklisted words present: {bad}"
    assert "Invalidated on a 1h close" in call, "missing exact invalidation"


def main() -> None:
    check(CALL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
