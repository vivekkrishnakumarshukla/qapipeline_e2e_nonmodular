from __future__ import annotations
from python_agents.shared.schemas import QualityScore
from python_agents.shared.llm_router import DirectStructuredClient


def deterministic_rule_score(story: dict) -> tuple[int, list[str]]:
    score = 0
    missing: list[str] = []
    title = story.get('title', '') or story.get('summary', '')
    description = story.get('description', '')
    ac = story.get('acceptance_criteria', '') or story.get('gherkin', '')

    if len(title) >= 10:
        score += 20
    else:
        missing.append('clear title >= 10 chars')

    if len(description) >= 20:
        score += 15
    else:
        missing.append('detailed description')

    if len(ac) >= 30:
        score += 20
    else:
        missing.append('acceptance criteria >= 30 chars')

    if all(word in ac.lower() for word in ['given', 'when', 'then']):
        score += 25
    else:
        missing.append('Given/When/Then structure')

    return score, missing


def score_requirement(story: dict) -> QualityScore:
    rule, missing = deterministic_rule_score(story)
    fallback = QualityScore(
        overall=rule,
        rule_score=rule,
        semantic_score=0,
        missing_fields=missing,
        recommendation='ingest' if rule >= 80 else 'ingest_with_warning' if rule >= 60 else 'skip',
    )

    if rule < 50:
        return fallback

    prompt = f'''
You are a senior QA architect. Score the semantic testability of this requirement from 0 to 20.
Return JSON for QualityScore with fields: overall, rule_score, semantic_score, missing_fields, recommendation.
Rule score is fixed: {rule}. Missing fields from deterministic rules: {missing}.
Recommendation: ingest if total >= 80, ingest_with_warning if >= 60 else skip.
Requirement:
{story}
'''
    client = DirectStructuredClient()
    result = client.complete_json(prompt, QualityScore, fallback)
    if result.rule_score != rule:
        result.rule_score = rule
        result.overall = min(100, rule + result.semantic_score)
    return result
