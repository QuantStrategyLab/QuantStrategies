from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_workflow_has_no_old_service_artifact_or_profile_default():
    workflow = (ROOT / ".github/workflows/reusable-drift-check.yml").read_text()
    assert "personal_ai_service" not in workflow
    assert "AI_SERVICE_RESEARCH_PROFILE ||" not in workflow
