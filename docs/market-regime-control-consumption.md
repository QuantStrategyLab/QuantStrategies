# Market regime and QQQ observations

For nonempty weight targets, enabling `market_regime_control_enabled` requires
an independent `market_regime_control_expected` binding. It must include
`plugin`, `schema_version`, `as_of`, `valid_until` and `payload_sha256`.
The signal date must match `as_of`. The decision date must fall between
`as_of` and `valid_until`, inclusive.

Hash the source payload as compact UTF-8 JSON with sorted keys, ASCII escapes
and no nonfinite values. An invalid binding makes ordinary targets unavailable.
An explicit scalar of zero is valid. An invalid scalar cannot authorize a sale.

Global ETF rotation can also consume a QQQ observation for diagnostics.
Supply `qqq_observer_expected_binding` with `producer`, `input` and a lowercase
`payload_sha256`. Without a binding the entrypoint omits the observation.
If validation fails or the optional validator is absent, it reports the
observation as invalid or unavailable. The observation never changes weights.
