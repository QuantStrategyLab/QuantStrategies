def test_explicit_session_research_parameter_does_not_enter_runtime_config_or_compute(
    monkeypatch,
):
    import inspect
    import us_equity_strategies.entrypoints as entrypoints

    # Production public wrappers retain their original signatures and never
    # pass the new keyword to either private builder.
    for name in (
        "compute_tqqq_growth_income_decision",
        "evaluate_soxl_soxx_trend_income",
    ):
        function = getattr(entrypoints, name)
        assert (
            "research_session_successor" not in inspect.signature(function).parameters
        )
        assert "research_session_successor" not in inspect.getsource(function)

    observed = []
    marker = object()

    def builder(context, **kwargs):
        observed.append(kwargs)
        return marker

    monkeypatch.setattr(entrypoints, "_build_tqqq_growth_income_decision", builder)
    monkeypatch.setattr(entrypoints, "_build_soxl_soxx_trend_income_decision", builder)
    monkeypatch.setattr(
        entrypoints, "apply_risk_gate", lambda decision, **kwargs: decision
    )
    monkeypatch.setattr(
        entrypoints, "record_strategy_decision", lambda *args, **kwargs: None
    )
    assert entrypoints.compute_tqqq_growth_income_decision(None) is marker
    assert entrypoints.evaluate_soxl_soxx_trend_income(None) is marker
    assert observed == [{}, {}]
