"""ETH Tomorrow: Sharpest Price Call Wins $3 — make.fun entry.

Writes a single short ETH forecast for tomorrow to entry.txt inside
$MAKEFUN_OUTPUT_DIR. The entry is a fixed, deterministic text: one clear
price call, the thesis behind it, and a concrete invalidation level, so
every run produces byte-identical output.
"""

import os
import sys

# The forecast, written from fresh CoinGecko data at ~04:40 WIB Sun 06 Dec
# 2026: ETH $1,341.05, -11.27% in 24h, -19.86% in 7d, 24h high $1,511.33,
# 24h low $1,253.92. BTC crashed to ~$42,000-44,000 over the same days.
ENTRY = (
    "ETH falls to $1,200 tomorrow. The $1,800-to-$1,341 two-day flush has "
    "produced no bounce: leveraged longs are still being liquidated into "
    "thin weekend liquidity while BTC leads the market down from $60k "
    "toward $42k, so each rally is sold into, not bought. A daily close "
    "back above $1,511, the 24h high, voids the call."
)


def resolve_output_dir():
    """Return the output directory, honouring the grader's env var."""
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return out


def entry_destination():
    """Full path of the file the entry lands in, created by main()."""
    return os.path.join(resolve_output_dir(), "entry.txt")


def main():
    text = ENTRY
    if not (1 <= len(text) <= 600):
        print(f"entry is {len(text)} chars, must be 1-600", file=sys.stderr)
        return 1
    dest = entry_destination()
    os.makedirs(resolve_output_dir(), exist_ok=True)
    # Write straight to the destination file: no temp, staging or dot
    # files ever appear inside the output directory during the run.
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
