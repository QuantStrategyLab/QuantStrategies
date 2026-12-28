# Nasdaq and S&P 500 contribution inputs

The `nasdaq_sp500_smart_dca` profile defaults to ordinary contributions.
With `smart_multiplier_enabled` set to false, sizing needs no price history.

With the multiplier enabled, supply at least one signal symbol. For each
symbol the strategy first checks `technical_indicator_snapshot`. A usable
payload includes a price and a long moving average, for example `close` and
`sma200`. The strategy also accepts `price` and `ma200`.

If the snapshot is missing or incomplete, the strategy looks up the symbol
in `prefetched_market_history`. Supply a series of closes or a data frame
with a `close` column. A missing fallback raises `ValueError`. The strategy
does not fetch history from a broker.
