#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call
for tomorrow plus the single catalyst behind it.

The call: SOL has bounced off the $58.88 low while perpetual funding
sits negative, meaning shorts are crowded and paying to stay short.
A push through today's $63.27 high forces those shorts to buy back,
and that covering flow — not fresh longs — carries the close higher.
"""

import os

LINE = (
    "SOL closes tomorrow at $66.40: shorts on negative funding get "
    "squeezed through today's $63.27 high, and their forced buybacks, "
    "not new longs, do the lifting."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
