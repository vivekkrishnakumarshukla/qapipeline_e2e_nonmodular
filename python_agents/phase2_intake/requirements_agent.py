from __future__ import annotations
from python_agents.shared.schemas import TestScenario, AgentMessage
from python_agents.shared.event_names import EventNames
from python_agents.shared.artifacts import artifact_store
from python_agents.shared.bus import AgentBus
from .quality_gate import score_requirement
from .chroma_store import ChromaScenarioStore


def normalize_to_scenario(story: dict) -> TestScenario:
    quality = score_requirement(story)
    source_id = story.get('source_id') or story.get('key') or story.get('id') or 'manual-input'
    title = story.get('title') or story.get('summary') or source_id
    ac = story.get('acceptance_criteria') or story.get('gherkin') or story.get('description', '')
    gherkin = ac if 'given' in ac.lower() else f"Given {story.get('description', title)}\nWhen user performs the requested behavior\nThen the expected outcome should be verified"
    return TestScenario(
        source_id=source_id,
        title=title,
        description=story.get('description', ''),
        gherkin=gherkin,
        tags=story.get('tags', ['@generated']),
        priority=story.get('priority', 'P2'),
        quality_score=quality,
        traceability={'source': source_id},
    )


def ingest_requirement(story: dict, bus: AgentBus | None = None) -> TestScenario | None:
    scenario = normalize_to_scenario(story)
    if scenario.quality_score.recommendation == 'skip':
        artifact_store.write_json(f'skipped_requirements/{scenario.source_id}.json', scenario.model_dump())
        return None
    artifact_store.write_json(f'normalized_scenarios/{scenario.source_id}.json', scenario.model_dump())
    ChromaScenarioStore().upsert([scenario])
    (bus or AgentBus()).publish('stream:phase2', AgentMessage(
        event_name=EventNames.REQUIREMENT_INGESTED,
        phase='phase2_intake',
        agent_id='requirements-agent',
        type='done',
        payload={'scenario_id': scenario.id, 'source_id': scenario.source_id, 'quality': scenario.quality_score.model_dump()},
    ))
    return scenario
