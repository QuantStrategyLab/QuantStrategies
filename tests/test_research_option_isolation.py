import pytest
from quant_platform_kit.common.strategy_contracts import StrategyContext

from us_equity_strategies.entrypoints import evaluate_soxl_soxx_trend_income
from us_equity_strategies.option_overlay_retirement import OptionOverlayRetiredError


@pytest.mark.parametrize("enabled", [False, True])
def test_production_builder_rejects_research_option_recipe(enabled):
    config = {
        "option_overlay_enabled": enabled,
        "option_income_overlay_enabled": enabled,
        "option_income_overlay_recipe": "soxx_put_credit_spread_income_v1",
    }
    with pytest.raises(OptionOverlayRetiredError):
        evaluate_soxl_soxx_trend_income(StrategyContext(as_of="2024-01-03", runtime_config=config))
