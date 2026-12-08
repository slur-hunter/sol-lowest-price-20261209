# SOL Lowest Price — $52.10 retest of the three-year low

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/slur-hunter/sol-lowest-price-20261209/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/slur-hunter/sol-lowest-price-20261209/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for [make.fun](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) competition
`u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b` —
"Prediction: Solana's Lowest Price in the Next 24 Hours".

## The prediction

The program writes exactly one line to `<MAKEFUN_OUTPUT_DIR>/entry.txt`:

```text
$52.10 — retest of the three-year low: the 14% bounce from $52.10 stalled at $61 and SOL rolled over to $58.58.
```

111 characters, 113 bytes (UTF-8), one exact number, no range, no
direction, no hedge. The call: SOL retests its three-year low of $52.10
as its lowest price in the next 24 hours.

## Mechanism (exactly what `main.py` does)

`main.py` is Python 3.13 standard library only (`os`). No network, no
time, no randomness, no reads outside the repository. It is deterministic:
the same embedded snapshot always yields the same line.

1. **Snapshot as data.** `SNAPSHOT` in `main.py` embeds the market
   snapshot: live quote 9 Dec 2026 ~00:12 WIB (SOL $59.05, 24h low $58.63,
   24h high $61.01, 24h change -2.01%); daily sessions 8 Dec
   (O $59.94, H $61.09, L $58.58, C $59.93), 7 Dec (O $61.20, H $62.97,
   L $58.94, C $59.15), 6 Dec (O $56.62, H $63.00, L $56.49, C $61.20),
   5 Dec (O $57.61, H $58.14, L $53.02, C $56.63); 5-session trend
   -12.74%, 1-month trend -30.83%; RSI ~29–30 (oversold), MACD negative;
   moving averages 7d $61.96, 20d $67.93, 50d $81.65, 200d $86.60;
   three-year low $52.10 with a +14% bounce off it; supports
   $58.66/$58.02/$57.14/$56.20/$52.58/$52.10/$51.74/$50/$48.38/$45.00
   and resistances $60.13/$60.49/$62.31/$62.73/$65.00/$67.83/$70/$74.10.
2. **Derivation (`derive_target`).** Bounce ceiling =
   $52.10 × 1.14 = $59.39. Fade test: current price $59.05 is below the
   bounce ceiling $59.39 AND below the 7d SMA $61.96, with 24h change
   negative (-2.01%) and the 5-session trend negative (-12.74%) — so the
   bounce has faded. When the fade test holds, the target is the
   three-year low itself, $52.10 (asserted in code). If the fade test ever
   failed, the fallback would be the nearest support below the current
   price.
3. **Line construction (`build_line`).** The target, the 14% bounce, the
   $52.10 low, the stall level (whole-dollar round of the 24h high
   $61.01 → $61) and the rollover level (8 Dec session low $58.58) are
   all formatted from the computed values and the snapshot — the line is
   assembled by code, not printed as a hardcoded string.
4. **I/O contract.** The program honours `MAKEFUN_INPUT_DIR` (default
   `/input`, unused — all data is embedded) and `MAKEFUN_OUTPUT_DIR`
   (default `/output`), creates the output directory if needed, writes
   only `entry.txt`, validates the 1–180 character gate itself, and exits
   0.

## Sources

- CoinGecko SOL markets, verified live 9 Dec 2026 ~00:12 WIB:
  $59.05, 24h low $58.63, 24h high $61.01, 24h change -2.01%.
- Daily sessions, trend, RSI/MACD, moving averages, supports and
  resistances: build brief market snapshot (8–5 Dec 2026 sessions).
- Competition rules: `RULES.txt` in the kit
  (`~/workspace/makefun-kit-sol/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b-kit/`,
  gate 1–180 UTF-8 chars; judge = house judge win rate, z-ai/glm-5.3-flash,
  pairwise, both label orders, margin 1–5, Bradley-Terry).

## Verification

- Run twice with the standalone Python 3.13
  (`~/workspace/tools/python3.13/python/bin/python3.13`): both runs exit
  0 and produce byte-identical `entry.txt`, sha256
  `501050a003de0a11d5da7b88f43db757932f4ddb585a6825d336db9cf8cc1738`
  (both runs). Gate check on that output: UTF-8, 111 chars (1–180),
  non-whitespace → passes the published gate criterion.
- `makefun grade-local --kit . --bot <repo> --driver process` from the kit
  dir: REFUSED by the tool itself — "its scorer and reference data are
  not published in the kit, so the house grades it from its competition
  directory" (exit 1). This is the sealed-scorer case: no local Valid
  number exists to record, and none is faked here. The published gate
  criterion (RULES.txt: UTF-8 text, 1–180 chars, not only whitespace)
  is instead verified directly on the program's output below.
- Imports: `os` only (stdlib). No network, no time, no randomness.

## License

MIT — see `LICENSE`.
