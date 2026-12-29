# Global ETF rotation evidence

The [research specification](research-spec.json) requires point-in-time inputs.
The [data manifest](data-manifest.json) records that the immutable historical
manifest, replay evidence and actual trading results are absent. The evidence
gate rejects a promotion based on these files alone.

The [optimization specification](optimization-spec.json) defines an experiment.
The [configuration snapshot](config-snapshot.json), [benchmark registry](benchmark-registry.json),
[cost model](cost-model.json) and [trial ledger](trial-ledger.json) describe
its assumptions. Synthetic drift checks cannot establish historical performance.
