.PHONY: infra-up install validate-foundation ingest generate validate-architecture review execute report zip

infra-up:
	docker compose -f infra/docker/docker-compose.yml up -d

install:
	pip install -r requirements.txt
	pnpm install

validate-foundation:
	python -m python_agents.phase1_foundation.bootstrap_validate

ingest:
	python -m python_agents.phase2_intake.main --input samples/requirements/login_story.json

generate:
	python -m python_agents.phase3_generation.main --scenario samples/requirements/login_story.json --repo qa-framework

validate-architecture:
	python -m python_agents.phase3_generation.playwright_architecture_validator --repo qa-framework

review:
	python -m python_agents.phase4_review_execution.main --repo qa-framework --mode review

execute:
	python -m python_agents.phase4_review_execution.main --repo qa-framework --mode execute --project chromium

report:
	python -m python_agents.phase6_reporting_validation.main --repo qa-framework
