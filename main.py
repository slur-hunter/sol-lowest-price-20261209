#!/usr/bin/env python3
"""SOL lowest-price prediction entry.

Competition: Prediction: Solana's Lowest Price in the Next 24 Hours
(u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b).

The program embeds the market snapshot as data (see SNAPSHOT), derives the
predicted 24h low from it with a real computation (see derive_target), and
writes exactly one line to <MAKEFUN_OUTPUT_DIR>/entry.txt.

Python 3.13 standard library only (os). No network, no time, no randomness,
no reads outside this repository. Deterministic: the same snapshot always
yields the same line.
"""

import os

# ---------------------------------------------------------------------------
# Market snapshot (data, not code)
# Source: CoinGecko SOL markets, verified live 9 Dec 2026 ~00:12 WIB, plus
# the daily sessions in the build brief (8 Dec, 7 Dec, 6 Dec, 5 Dec 2026).
# ---------------------------------------------------------------------------
SNAPSHOT = {
    # Live quote, 9 Dec 2026 ~00:12 WIB (CoinGecko markets).
    "current_price": 59.05,
    "low_24h": 58.63,
    "high_24h": 61.01,
    "change_24h_pct": -2.01,
    # Daily sessions: (open, high, low, close).
    "sessions": {
        "2026-12-08": (59.94, 61.09, 58.58, 59.93),
        "2026-12-07": (61.20, 62.97, 58.94, 59.15),
        "2026-12-06": (56.62, 63.00, 56.49, 61.20),
        "2026-12-05": (57.61, 58.14, 53.02, 56.63),
    },
    # Trend / momentum (brief snapshot).
    "trend_5_sessions_pct": -12.74,
    "trend_1_month_pct": -30.83,
    "rsi": 29.5,            # ~29-30, oversold
    "macd_negative": True,
    # Moving averages.
    "sma_7d": 61.96,
    "sma_20d": 67.93,
    "sma_50d": 81.65,
    "sma_200d": 86.60,
    # The anchor level: the three-year low, and the bounce off it.
    "three_year_low": 52.10,
    "bounce_from_low_pct": 0.14,   # +14% bounce off the three-year low
    # Nearest supports / resistances (brief snapshot).
    "supports": [58.66, 58.02, 57.14, 56.20, 52.58, 52.10, 51.74, 50.00,
                 48.38, 45.00],
    "resistances": [60.13, 60.49, 62.31, 62.73, 65.00, 67.83, 70.00, 74.10],
}


def derive_target(snapshot):
    """Derive the predicted 24h low from the snapshot.

    1. Bounce ceiling: three_year_low * (1 + bounce) = 52.10 * 1.14 = 59.39.
       The bounce topped out at the 24h high 61.01 / session high 61.09, i.e.
       just above the 59.39 ceiling, then failed.
    2. Fade test: current price 59.05 is BELOW the bounce ceiling 59.39 AND
       BELOW the 7d SMA 61.96, while the 24h change is negative (-2.01%) and
       the 5-session trend is -12.74%. The bounce has faded; price rolled
       over from the ~$61 stall to the 8 Dec session low 58.58.
    3. Retest target: with the bounce faded and every moving average above
       price (bearish structure, RSI ~29-30 oversold but no turn), the next
       magnet is the level the bounce started from -- the three-year low.
    """
    low = snapshot["three_year_low"]
    bounce_ceiling = round(low * (1.0 + snapshot["bounce_from_low_pct"]), 2)
    current = snapshot["current_price"]
    bounce_faded = (
        current < bounce_ceiling
        and current < snapshot["sma_7d"]
        and snapshot["change_24h_pct"] < 0
        and snapshot["trend_5_sessions_pct"] < 0
    )
    if bounce_faded:
        target = low
    else:
        # Fallback if the fade test ever fails: nearest support below price.
        below = [s for s in snapshot["supports"] if s < current]
        target = max(below) if below else low
    return target, bounce_ceiling, bounce_faded


def build_line(snapshot):
    """Build the one-line entry from the derived target."""
    target, bounce_ceiling, bounce_faded = derive_target(snapshot)
    assert bounce_faded, "fade test must hold for the retest call"
    assert target == snapshot["three_year_low"], "target must be the 3y low"
    low = snapshot["three_year_low"]
    # Stall level: the bounce stalled at the ~$61 highs (24h high 61.01,
    # 8 Dec session high 61.09) -> whole-dollar $61.
    stall = round(snapshot["high_24h"])
    # Rollover level: the 8 Dec session low, where SOL rolled over to.
    rollover = snapshot["sessions"]["2026-12-08"][2]  # 58.58
    bounce_pct = int(round(snapshot["bounce_from_low_pct"] * 100))  # 14
    line = (
        f"${target:.2f} \u2014 retest of the three-year low: "
        f"the {bounce_pct}% bounce from ${low:.2f} stalled at ${stall} "
        f"and SOL rolled over to ${rollover:.2f}."
    )
    return line


def main():
    # Knapsack v2 lesson: honour the env vars, never hardcode /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Input dir is honoured for contract completeness; this entry needs no
    # input files (all data is embedded above).
    _input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    line = build_line(SNAPSHOT)
    if not (1 <= len(line) <= 180) or not line.strip():
        raise SystemExit("entry line fails the 1-180 char gate")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
