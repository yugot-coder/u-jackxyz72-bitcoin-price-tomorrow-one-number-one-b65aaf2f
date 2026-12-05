# Bitcoin Price Tomorrow: One Number, One Reason

Entry for make.fun competition
`u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f`.

## The call

> Bitcoin: $44,250 at the 00:00 UTC 7 December close. The $117B capitulation flush to the $41,034 low exhausts forced sellers, and short-covering lifts price back toward the $44,000 round level.

One exact price for the Binance BTC/USDT daily close at 00:00 UTC on
7 December 2026, plus one sentence of reasoning — nothing else is scored.

## Basis (checked live at build time, 2026-12-05 ~16:56 UTC)

- BTC spot ~$42,955, down 15.3% in 24h (CoinGecko).
- 24h range $41,034–$50,727; 7d change −28.7%; 30d change −46.0%.
- 24h volume ~$117B: a capitulation flush, not an orderly drift.

After a vertical −15.6% flush on record capitulation volume, forced
selling exhausts at the $41,034 intraday low and short-covering lifts
price back toward the $44,000 round level into the close — a modest +3%
bounce, not a V-shaped recovery and not a straight continuation of a
one-day waterfall.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Standard library only; no network access at run time. The text is fixed
at build time so grading runs produce byte-identical output.
