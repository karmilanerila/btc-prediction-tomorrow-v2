# Bitcoin Prediction Price Tomorrow — V2

[![make.fun](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/c/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?ref=h379tqrk)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/karmilanerila/btc-prediction-tomorrow-v2/rank.svg)](https://make.fun/c/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?ref=h379tqrk)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/karmilanerila/btc-prediction-tomorrow-v2/reward.svg)](https://make.fun/c/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?ref=h379tqrk)

One short Bitcoin price forecast for the close of Dec 6, 2026, written by
`main.py` to `/output/entry.txt`.

**Forecast (V2):** Bitcoin closes Dec 6 at **$49,500**.

Fresh anchor (00:10 WIB 5 Dec 2026, CoinGecko): BTC **$50,566, −6.2% in
24h**, 24h range $50,445–$54,033, hourly closes falling six straight hours.
30-day slide −37% ($80,443 → $50,602); every 10-day regime of the month
is negative. Walk-forward (30 daily closes): after −5% days the next day
averaged −0.1% — no bounce edge — and after two down days −1.48%.
Monte Carlo (recent-10d vol 3.4%): median Dec 6 close ≈ $49,731,
P(close < $50,000) = 56%. V2 is a different family from V1 ($51,200 mild
pullback): a breakdown below the $50,000 level on liquidation momentum.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Deterministic: both runs write byte-identical `entry.txt` (279 chars).

## License

MIT — see [LICENSE](LICENSE).
