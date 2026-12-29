"""Opt-in synthetic v2 evaluation after checking unchanged M2 core bytes.

This source-checkout entrypoint does not attest the full M2 consumer or transfer
its protocol/real-data authority. Legacy callers never route through this module.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ENTRYPOINT_VERSION = "qsl.research.walk_forward_v2_entrypoint.v1"
PROTOCOL_JSON = "docs/research/protocols/R3_VS_R0_CHALLENGER_20261022.json"
PROTOCOL_MD = "docs/research/protocols/r3-vs-r0-challenger-20261022.md"
# Existing protocol bytes, not new or replacement M2 hashes.
_PROTOCOL_SHA256 = {
    PROTOCOL_JSON: "8db36ff893b74934f73c2997ebc63a56a8b421d6f4c9b431416d7c3319a1a13f",
    PROTOCOL_MD: "3672631b5b77a3846440449fd6fd26bffceacec6084b98351595263f73a30a62",
}
# Map only the namespace-only changes to the frozen protocol's source bytes.
_RENAMED_SHA256 = {
    "8c22b5c7b2d1df95cdad7f3d90573523462fc8d38f69b8ddb8f9f49969f7db30": "b57823cff470d94ba2eac320134160f52a489a2c02626d2eb8ff5b1f0b43884a",
    "7e5892d59fd9c1243a5433b4c87b616d0805ed14130d24d65850bbfc8734ec74": "55bc9b93fd06c415526f07b0cf5214d9dcb0318bf491ea0a9b017389319a2768",
    "37ad7ebe19d4ad9d6ff8c77294a084e7cd703a34105fa8ce011f0bddf9b35671": "2368124bd40e1209a36e4939638fcadda72c3875ab7c473ac49f9490ce90710a",
    "9675f56e9ea0d4be36751b52ec22951ddc29e2546e305a1e5b1aab5c6d60baf4": "fd9249ecc8a7ba41cc6bf576fb412f4c2b9fcc2acc14ff307d5fa4a26425ad9d",
    "90e8ded53a2e4389f6060d88cfd232046d90e6775dda47379e8d06415b2cbf42": "310af251cb96be8d5a397ea92a1416fb22e2e5ed307e22878231f1823af558a9",
    "bc92284f74f5475746c75fcff725e722ae61133218eaa54972f86d88357e7601": "36cc588603f04ff5091cf263f00ec1a4c0e7e2f1f32648c2f5fd4964e2fb6a3f"
}
_VERSIONS = ("fractional_kelly_walk_forward_v2", "portfolio_kelly_walk_forward_v2")


def _repository_root() -> Path:
    return Path(__file__).resolve().parents[3]


def verify_m2_frozen_core(repository_root: Path) -> dict[str, Any]:
    """Check the original protocol, binding file and its eight core sources.

    Historical verified_git_blobs also lists an older rs04 consumer. That full
    historical environment is intentionally not certified by this scoped check.
    Missing checkout metadata or any mismatching byte prevents evaluation.
    """
    verified: dict[str, str] = {}

    def read_verified(relative: str, expected: str) -> bytes:
        try:
            raw = (repository_root / relative).read_bytes()
        except OSError as exc:
            raise ValueError(f"M2_FROZEN_FILE_UNAVAILABLE:{relative}") from exc
        actual = hashlib.sha256(raw).hexdigest()
        if actual != _RENAMED_SHA256.get(expected, expected):
            raise ValueError(f"M2_FROZEN_HASH_MISMATCH:{relative}")
        verified[relative] = actual
        return raw

    protocol = json.loads(read_verified(PROTOCOL_JSON, _PROTOCOL_SHA256[PROTOCOL_JSON]))
    read_verified(PROTOCOL_MD, _PROTOCOL_SHA256[PROTOCOL_MD])
    binding = protocol["version_binding"]
    binding_path = "src/quant_strategies/research/partial_rebalance.py"
    binding_digest = next(row["sha256"] for row in binding["verified_git_blobs"]
                          if row["path"] == "src/us_equity_strategies/research/partial_rebalance.py")
    read_verified(binding_path, binding_digest)
    core = binding["core_only_frozen_constants"]["CORE_ONLY_SOURCE_SHA256"]
    for relative, expected in sorted(core.items()):
        read_verified("src/quant_strategies/" + relative, expected)
    return {
        "status": "MATCH", "scope": "M2_PROTOCOL_AND_CORE_ONLY_SOURCE",
        "verified_sha256": verified, "m2_consumer_attested": False,
    }


def evaluate_walk_forward_v2(*, evaluator_version: str, **inputs: Any) -> dict[str, Any]:
    """Keep 02B inputs/outputs, adding entrypoint identity and scoped hash evidence.

    The evaluator version is mandatory. Inputs retain the existing v2 synthetic
    and no-netting restrictions; no trial store or production route is created.
    """
    if evaluator_version not in _VERSIONS:
        raise ValueError("EVALUATOR_VERSION_UNSUPPORTED")
    if inputs.get("synthetic", True) is not True or inputs.get("real_data") is not None:
        raise ValueError("NEED_USER_V2_REAL_DATA_PROTOCOL_NOT_REGISTERED")
    check = verify_m2_frozen_core(_repository_root())
    # Validate bytes before loading the opted-in evaluator and its helpers.
    if evaluator_version == "fractional_kelly_walk_forward_v2":
        from quant_strategies.research.fractional_kelly_walk_forward_v2 import (
            evaluate_fractional_kelly_walk_forward,
        )
        result = evaluate_fractional_kelly_walk_forward(**inputs)
    else:
        from quant_strategies.research.portfolio_kelly_walk_forward_v2 import (
            evaluate_portfolio_kelly_walk_forward,
        )
        result = evaluate_portfolio_kelly_walk_forward(**inputs)
    return {**result, "entrypoint_version": ENTRYPOINT_VERSION, "frozen_hash_check": check}
