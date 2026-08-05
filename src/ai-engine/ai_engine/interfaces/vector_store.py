from abc import ABC, abstractmethod
from dataclasses import dataclass


EMBEDDING_DIMENSIONS = 1024


@dataclass(frozen=True)
class VectorSearchQuery:
    text: str
    top_k: int = 5


@dataclass(frozen=True)
class VectorSearchResult:
    document_id: int
    policy_id: int
    content: str
    source_url: str
    score: float


class BaseVectorStore(ABC):
    embedding_dimensions: int = EMBEDDING_DIMENSIONS

    @abstractmethod
    async def search(self, query: VectorSearchQuery) -> list[VectorSearchResult]:
        """Search official policy documents with pgvector-backed embeddings."""
