"""One number, one reason: Bitcoin next Friday (2026-12-25).

Writes the single entry line to /output/entry.txt (falling back to a local
output/ directory when /output is not writable, for local runs).
"""

import os

LINE = (
    "BTC $44,750 next Friday, Dec 25: $9.9B quarterly options expire "
    "08:00 UTC, yet $62,000 max pain sits 36% overhead \u2014 too far to "
    "pin a thin Christmas book."
)


def main() -> None:
    # Gate: one line, 1-160 chars. The call: max pain too far overhead to
    # pin price into the Dec 25 quarterly expiry, so thin holiday
    # liquidity drifts lower instead of being pulled up.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
