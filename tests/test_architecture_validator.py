from python_agents.phase3_generation.playwright_architecture_validator import validate_repo

def test_sample_framework_architecture_is_valid():
    report = validate_repo('qa-framework')
    assert report.ok, [i.model_dump() for i in report.issues]
