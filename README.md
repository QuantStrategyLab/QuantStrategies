# UsEquityStrategies

## What this is

This Python library supplies strategy definitions, input contracts and decision
functions to the broker adapters. QuantPlatformKit supplies shared types and
risk checks. UsEquitySnapshotPipelines produces research inputs and shadow records.

The system runs one portfolio with three parts.

- **Core** uses frozen rules for monthly fund allocation. Its code name is V2.
- **Intraday** takes long or short Nasdaq 100 exposure through leveraged ETFs.
  It has a small fixed share and closes its positions each evening.
- **Trend** holds one trend-following fund at a small fixed share.

## Architecture

Each part has four lanes. Off disables it. Shadow records decisions only.
Paper uses the broker's practice account. Live uses a real account.
A deterministic gate decides whether execution is allowed. AI review is advisory.

Cloud schedulers trigger trading. QuantRuntimeSettings owns settings and the
web console. Operators see portfolio state there and in Telegram. Older
platform services still report balances and positions for the daily digest.
Their individual strategy schedules are paused.

## Quick start

Use Python 3.11 in a virtual environment with access to the pinned
QuantPlatformKit revision. Run these commands from the repository root.

```bash
python -m pip install -e .
python -c 'from us_equity_strategies import get_strategy_definition as get; print(get("global_etf_rotation").profile)'
python scripts/run_walk_forward_backtest.py --list-lifecycle-profiles
```

The first example reads a catalog entry. The second lists the profiles used
by the drift preflight. Neither command runs a trading session.

## Configuration

A platform resolves a profile with `get_strategy_entrypoint` and supplies
a strategy context with its inputs and runtime settings. Catalog defaults
and packaged JSON files describe compatible inputs. A catalog entry alone
does not enable a schedule or authorize execution.

## Local checks

```bash
python -m pip install -e '.[research]' numpy pandas pandas_market_calendars pytz pytest pytest-cov jsonschema ruff==0.15.22
ruff check .
PYTHONPATH=src python -m pytest -q tests --ignore=tests/research/test_rs04_mechanism_comparison.py
```

The excluded comparison needs the isolated security-netting dependency in
[CI](.github/workflows/ci.yml). CI also checks statistics, execution models
and net reports against separate pinned revisions.

## Repository layout

- [Package](src/us_equity_strategies/) contains the catalog, strategies and adapters.
- [Scripts](scripts/) support drift checks, evidence validation and research.
- [Tests](tests/) cover decisions, contracts and research boundaries.
- [Documentation](docs/README.md) lists input contracts and frozen research files.

## Security

Keep credentials, deployment settings, broker connections and order submission
out of this library. Never use research output to bypass a stop, change a
risk limit or enable live trading. Follow the [security policy](SECURITY.md)
for confidential reports.

## Contributing

See the [contribution guide](CONTRIBUTING.md) and [code of conduct](CODE_OF_CONDUCT.md).

## License

[MIT](LICENSE)
