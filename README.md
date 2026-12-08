# SOL Lowest Price — Next 24 Hours

[![make.fun](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Vins1206/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Vins1206/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

A [make.fun](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) entry for **Prediction: Solana's Lowest Price in the Next 24 Hours** ($2 USDC, top 3 paid).

## What it does

`main.py` (pure Python stdlib, no network) writes one short line to `/output/entry.txt`: a single predicted lowest SOL price in USD for the next 24 hours, plus a few words on why.

**The call:** `$57.85 — SOL breaks the $58.70 low, flushes weak longs, and buyers defend $57.85.`

**Why $57.85:** checked live before writing — SOL ~$59.80 on 2026-12-08 21:31 WIB (CoinGecko $59.79, Binance US $59.93), 24h range $58.70–$62.22, down ~1.5% on the day. SOL was already pressing its $58.70 low, so the call breaks that level by $0.85 instead of guessing a bounce from it: a flush of weak longs, then buyers defend the next round number down.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Output is one line, 81 characters, UTF-8 — inside the scorer's 1–180 character gate.

## License

MIT — see [LICENSE](LICENSE).
