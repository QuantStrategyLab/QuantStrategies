# Income allocation budget

`build_income_layer_plan` locks the greater of the current value of income
holdings and the desired allocation. Disabling the layer stops new allocation.
It does not release existing holdings. Standalone TQQQ and SOXL plans deduct
the locked value before allocating the rest of the portfolio.

The combined portfolio applies its budget once to raw member signals.
`allocate_income_budget` treats income weights as minima. Existing positions
in the target mix count toward those minima. A shortfall comes first from
non-income targets, then from income weights above their own minima.
The helper preserves the total invested weight and implicit cash.

For example, a target weight of 0.6 in SPY can fund a minimum of 0.1 in SGOV.
The resulting weights are 0.5 in SPY and 0.1 in SGOV, leaving 0.4 in cash.

Invalid inputs or insufficient funding raise `IncomeBudgetError`. The caller
must treat the decision as unavailable. Substituting zero weights could cause
an unintended sale. Independent platform risk controls still apply.
