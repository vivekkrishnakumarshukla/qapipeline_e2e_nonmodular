from __future__ import annotations
from pydantic import BaseModel, Field, field_validator
from typing import Literal, Any
from datetime import datetime
import uuid

SCHEMA_VERSION = '1.0.0'

class AgentMessage(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    schema_version: str = SCHEMA_VERSION
    event_name: str
    phase: str
    agent_id: str
    type: Literal['trigger','data','done','error','health']
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat())
    correlation_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    payload: dict[str, Any] = Field(default_factory=dict)

    @field_validator('schema_version')
    @classmethod
    def major_compatible(cls, v: str) -> str:
        if v.split('.')[0] != SCHEMA_VERSION.split('.')[0]:
            raise ValueError(f'Schema major mismatch: {v} != {SCHEMA_VERSION}')
        return v

class QualityScore(BaseModel):
    overall: int
    rule_score: int
    semantic_score: int
    missing_fields: list[str]
    recommendation: Literal['ingest','ingest_with_warning','skip']

class TestScenario(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    source_id: str
    title: str
    description: str
    gherkin: str
    tags: list[str] = Field(default_factory=list)
    priority: Literal['P0','P1','P2','P3'] = 'P2'
    quality_score: QualityScore
    traceability: dict[str, str] = Field(default_factory=dict)

class FrameworkLocator(BaseModel):
    page_name: str
    locator_name: str
    file_path: str
    selector_expression: str
    locator_type: str

class FrameworkMethod(BaseModel):
    page_name: str
    method_name: str
    file_path: str
    signature: str

class FrameworkCatalog(BaseModel):
    repo_path: str
    page_objects: dict[str, list[FrameworkLocator]] = Field(default_factory=dict)
    page_methods: dict[str, list[FrameworkMethod]] = Field(default_factory=dict)
    specs: list[str] = Field(default_factory=list)

class ValidationIssue(BaseModel):
    severity: Literal['error','warning']
    file_path: str
    message: str

class ValidationReport(BaseModel):
    ok: bool
    issues: list[ValidationIssue] = Field(default_factory=list)

class FailureClassification(BaseModel):
    execution_result_id: str
    category: Literal['app_bug','test_flaky','env_issue','data_issue','selector_issue','assertion_issue']
    confidence: Literal['high','medium','low']
    explanation: str
    auto_healable: bool
    retry_recommended: bool

class CodexRunResult(BaseModel):
    ok: bool
    exit_code: int
    stdout: str = ''
    stderr: str = ''
    final_message_path: str | None = None
