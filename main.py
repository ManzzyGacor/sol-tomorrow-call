"""SOL Tomorrow: The Sharpest One-Line Call — make.fun entry.

Writes one sentence (142 characters) to /output/entry.txt: an exact
SOL/USD price call for tomorrow (11 Dec 2026) plus the single catalyst
behind it.

Call, grounded in 10 Dec 2026 market data: SOL was trading near $60.60,
after buyers twice failed to hold above $62 and a 9 Dec bounce to $63.27
faded. Bitwise disclosed on 3 Dec that 99.99% of its BSOL staking ETF's
assets were staked, with redemptions facing a ~48-hour unstaking epoch —
sellable supply is locked while spot buyers reload the $60 dip.
"""

import os

CALL = (
    "SOL rises to $63.80 tomorrow as Bitwise's 99.99%-staked BSOL locks "
    "sellers for a 48-hour unstaking epoch while spot buyers reload "
    "the $60 dip."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
    assert 1 <= len(CALL) <= 160, "call must be 1-160 characters"
    assert CALL.strip(), "call must not be only whitespace"
    # One sentence: the only periods are the decimals in $63.80 and
    # 99.99% and the final full stop.
    assert CALL.count(".") == 3 and CALL.endswith("."), "call must be one sentence"
    assert "$63.80" in CALL and "tomorrow" in CALL, "call needs price and day"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"Wrote {len(CALL)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
