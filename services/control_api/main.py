from __future__ import annotations
from fastapi import FastAPI
from pydantic import BaseModel
from python_agents.phase2_intake.requirements_agent import ingest_requirement
from python_agents.phase3_generation.generator_agent import TestGenerationAgent
from python_agents.phase2_intake.requirements_agent import normalize_to_scenario

app = FastAPI(title='Enterprise AI QA Pipeline Control API')

class RequirementPayload(BaseModel):
    story: dict

class GenerationPayload(BaseModel):
    story: dict
    repo_path: str = 'qa-framework'

@app.get('/health')
def health():
    return {'ok': True}

@app.post('/phase2/ingest')
def phase2_ingest(payload: RequirementPayload):
    scenario = ingest_requirement(payload.story)
    return {'ok': scenario is not None, 'scenario': scenario.model_dump() if scenario else None}

@app.post('/phase3/generate')
def phase3_generate(payload: GenerationPayload):
    scenario = normalize_to_scenario(payload.story)
    TestGenerationAgent(payload.repo_path).generate(scenario)
    return {'ok': True, 'scenario_id': scenario.id}
