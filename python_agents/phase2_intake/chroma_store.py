from __future__ import annotations
from python_agents.shared.config import settings
from python_agents.shared.schemas import TestScenario

class ChromaScenarioStore:
    def __init__(self):
        import chromadb
        self.client = chromadb.HttpClient(host=settings.chroma_host, port=settings.chroma_port)
        self.collection = self.client.get_or_create_collection('test-scenarios')

    def upsert(self, scenarios: list[TestScenario]) -> None:
        if not scenarios:
            return
        self.collection.upsert(
            ids=[s.id for s in scenarios],
            documents=[f'{s.title}\n{s.description}\n{s.gherkin}' for s in scenarios],
            metadatas=[{
                'source_id': s.source_id,
                'priority': s.priority,
                'quality_score': s.quality_score.overall,
                'tags': ','.join(s.tags),
            } for s in scenarios],
        )

    def search(self, query: str, top_k: int = 5) -> list[dict]:
        res = self.collection.query(query_texts=[query], n_results=top_k)
        out = []
        ids = res.get('ids', [[]])[0]
        docs = res.get('documents', [[]])[0]
        metas = res.get('metadatas', [[]])[0]
        dists = res.get('distances', [[]])[0]
        for i, item_id in enumerate(ids):
            out.append({'id': item_id, 'document': docs[i], 'metadata': metas[i], 'similarity': 1 - dists[i] if dists else None})
        return out
