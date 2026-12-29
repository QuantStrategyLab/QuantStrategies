# Strategy contracts and research inputs

- [Smart DCA input contract](nasdaq-sp500-smart-dca-input-contract.md) describes the inputs for the optional multiplier.
- [Income budget](income-budget-contract.md) explains holding locks and the treatment of reserved cash.
- [Market regime and QQQ observation contract](market-regime-control-consumption.md) covers signal validation and failure handling.
- [Global ETF evidence](evidence/global_etf_rotation/README.md) identifies the evidence that the promotion gate checks.
- [Fractional Kelly registration guide](research/fractional-kelly-preregistration.md) maps the trial identifiers to their model assumptions.
- [Frozen comparison protocol](research/protocols/r3-vs-r0-challenger-20261022.md) is verified byte for byte in its original language alongside its [JSON definition](research/protocols/R3_VS_R0_CHALLENGER_20261022.json).

Paths in historical registration and evidence fields identify the original
source revisions. Use Git history to read those records. The strategy library
does not load those paths as runtime settings.
