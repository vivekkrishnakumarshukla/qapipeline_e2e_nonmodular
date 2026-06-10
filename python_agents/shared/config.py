from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

    env: str = 'local'
    schema_version: str = '1.0.0'
    redis_url: str = 'redis://localhost:6379'
    database_url: str = 'postgresql+psycopg://qa:qa_secret@localhost:5432/qa_pipeline'
    chroma_host: str = 'localhost'
    chroma_port: int = 8000
    artifact_root: Path = Path('./artifacts')
    playwright_repo_path: Path = Path('./qa-framework')
    base_url: str = 'https://example.com'

    openai_api_key: str | None = None
    codex_model: str = 'gpt-5.4'
    codex_sandbox: str = 'workspace-write'
    codex_approval: str = 'never'
    codex_timeout_seconds: int = 900
    max_codex_invocations_per_feature: int = 3

    direct_api_provider: str = 'anthropic'
    anthropic_api_key: str | None = None
    anthropic_model: str = 'claude-sonnet-4-20250514'
    openai_structured_model: str = 'gpt-5.4'
    agent_daily_token_budget: int = 200_000
    max_direct_api_calls_per_pipeline_run: int = 50

    github_repo: str | None = None
    github_token: str | None = None
    slack_bot_token: str | None = None
    slack_channel: str = '#qa-pipeline'

settings = Settings()
settings.artifact_root.mkdir(parents=True, exist_ok=True)
