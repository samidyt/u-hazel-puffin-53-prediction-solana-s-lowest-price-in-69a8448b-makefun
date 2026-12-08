#!/usr/bin/env python3
"""One-line SOL lowest-price call for the make.fun bounty.

Prediction: Solana's Lowest Price in the Next 24 Hours
Window: ~21:10 WIB 08 Dec 2026 -> 21:10 WIB 09 Dec 2026.

Market snapshot checked 2026-12-08 ~14:10 UTC (21:10 WIB), multiple sources
(Finnhub/Binance, CoinGecko via Bybit/CoinGlass):
  - SOL ~$59.81-60.45, down ~4% in 24h, -17% in 7 days, -30.8% in 30 days
  - 24h range $58.62-$62.97; today (Dec 8) so far $58.68-$62.23
  - Dec 7: $58.94-$62.97, close $59.15
  - Dec 6: $56.49-$63.00, close $61.20
  - Dec 5: $53.02-$58.14, close $56.63 (the week's capitulation low)

The call is computed, not guessed. SOL bounced $53.02 -> $63.00 on
Dec 5-6, a $9.98 range, and has been fading ever since. The 61.8%
Fibonacci retracement of that bounce is:

    63.00 - 0.618 * (63.00 - 53.02) = 63.00 - 6.17 = $56.83

That level sits just above the Dec 6 low of $56.49, so it is where the
bounce's buyers last stepped in. A weak, downtrending SOL retests it
before the 24h window closes.

Stdlib only. No network, no clock, no files outside /output.
Writes one line to /output/entry.txt (no trailing newline).
"""

import os

BOUNCE_HIGH = 63.00   # Dec 6 high (USD)
BOUNCE_LOW = 53.02    # Dec 5 low (USD)
RETRACE = 0.618       # golden-ratio retracement of the bounce


def predicted_low() -> float:
    """61.8% retracement of the Dec 5-6 bounce, rounded to cents."""
    return round(BOUNCE_HIGH - RETRACE * (BOUNCE_HIGH - BOUNCE_LOW), 2)


def entry_line() -> str:
    price = predicted_low()
    return (
        f"${price:.2f} \u2014 61.8% Fibonacci retracement of the Dec 5\u20136 "
        "bounce, retesting the week's low."
    )


def main() -> None:
    line = entry_line()
    # Gate self-check: the sealed scorer requires 1-180 UTF-8 chars,
    # not only whitespace, one line.
    assert 1 <= len(line) <= 180, f"entry {len(line)} chars, outside gate"
    assert line.strip() and "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
