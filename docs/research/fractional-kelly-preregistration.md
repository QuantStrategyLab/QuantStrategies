# Fractional Kelly registrations

The [registration module](https://github.com/QuantStrategyLab/QuantStrategies/blob/53ac1aae97c48a46217842cea4647d96036a7d09/src/quant_strategies/research/fractional_kelly_preregistration.py)
defined the trial inputs until its removal. The [trial ledger](kelly_trial_ledger.json) records
separate identities for changes in signal construction.

- `rs04-kelly-soxl-v1` and `rs04-kelly-tqqq-v1` define the original controls.
- `rs04-kelly-soxl-v2` and `rs04-kelly-tqqq-v2` use split-adjusted signal prices.
- `rs04-kelly-soxl-v2-trsig` checks sensitivity to total-return signal prices.

The registrations inventory assumptions about two strategies. Both include
`market_regime_control`, `volatility_delever_retention` and `income_layer`.
The SOXL inventory also lists `blend_gate_volatility_delever`,
`blend_gate_rsi_bollinger_caps`, `runtime_risk_gate` and `option_income_overlay`.
The TQQQ inventory also lists `dual_drive_core`, `dual_drive_volatility_delever`,
`dual_drive_crisis_defense`, `option_growth_overlay` and `ai_extensions`.

These names describe the registered comparison. The data binding covers only
`no_plugin_core`. It does not establish full platform parity or authorize
execution. Production entrypoints reject retired option settings.
