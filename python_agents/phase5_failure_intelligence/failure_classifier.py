from __future__ import annotations
from python_agents.shared.schemas import FailureClassification
from python_agents.shared.llm_router import DirectStructuredClient


def classify_failure(execution_result_id: str, test_name: str, error: str, screenshot_hint: str | None = None) -> FailureClassification:
    fallback = FailureClassification(
        execution_result_id=execution_result_id,
        category='env_issue' if 'ECONNREFUSED' in error else 'selector_issue' if 'locator' in error.lower() or 'timeout' in error.lower() else 'app_bug',
        confidence='medium',
        explanation='Fallback deterministic classification used because Direct API is not configured or failed.',
        auto_healable=('locator' in error.lower() or 'timeout' in error.lower()),
        retry_recommended=('timeout' in error.lower() or 'ECONNRESET' in error),
    )
    prompt = f'''
Classify this Playwright failure for routing.
Return JSON matching FailureClassification.
Categories: app_bug, test_flaky, env_issue, data_issue, selector_issue, assertion_issue.
Auto-healable should be true only when a safe locator/pageObject patch is likely.

Execution ID: {execution_result_id}
Test: {test_name}
Error: {error}
Screenshot hint: {screenshot_hint}
'''
    return DirectStructuredClient().complete_json(prompt, FailureClassification, fallback)
