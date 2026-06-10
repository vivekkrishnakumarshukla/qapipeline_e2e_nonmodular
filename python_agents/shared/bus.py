from __future__ import annotations
import json
from redis import Redis
from .config import settings
from .schemas import AgentMessage

class AgentBus:
    """Small Redis Stream wrapper for cross-phase communication.

    All payloads are JSON strings and include schema_version/correlation_id.
    Teams can replay streams during integration and debugging.
    """
    def __init__(self, redis_url: str | None = None):
        self.redis = Redis.from_url(redis_url or settings.redis_url, decode_responses=True)

    def publish(self, stream: str, message: AgentMessage) -> str:
        return self.redis.xadd(stream, {'message': message.model_dump_json()})

    def health(self) -> bool:
        return self.redis.ping()

    def read_latest(self, stream: str, count: int = 10) -> list[AgentMessage]:
        rows = self.redis.xrevrange(stream, count=count)
        out: list[AgentMessage] = []
        for _, data in rows:
            raw = data.get('message')
            if raw:
                out.append(AgentMessage.model_validate_json(raw))
        return out
