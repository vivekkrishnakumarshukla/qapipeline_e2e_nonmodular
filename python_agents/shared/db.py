from sqlalchemy import create_engine, text
from .config import settings

engine = create_engine(settings.database_url, future=True)

def init_db() -> None:
    with engine.begin() as conn:
        conn.execute(text('''
        CREATE TABLE IF NOT EXISTS test_records (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            file_path TEXT NOT NULL,
            source_id TEXT,
            status TEXT DEFAULT 'active',
            pass_count INT DEFAULT 0,
            fail_count INT DEFAULT 0,
            last_run_at TIMESTAMP NULL
        )'''))
        conn.execute(text('''
        CREATE TABLE IF NOT EXISTS selector_history (
            id SERIAL PRIMARY KEY,
            selector TEXT NOT NULL,
            page_name TEXT NOT NULL,
            healed BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )'''))
        conn.execute(text('''
        CREATE TABLE IF NOT EXISTS pipeline_runs (
            id TEXT PRIMARY KEY,
            phase TEXT NOT NULL,
            status TEXT NOT NULL,
            details JSONB DEFAULT '{}'::jsonb,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )'''))
