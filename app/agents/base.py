from __future__ import annotations

from abc import ABC, abstractmethod

from app.llm import LLMBackend
from app.models import AgentResult, RunState, Task
from app.rag.store import InMemoryVectorStore


class BaseAgent(ABC):
    name: str
    role_prompt: str

    def __init__(self, llm: LLMBackend, store: InMemoryVectorStore) -> None:
        self.llm = llm
        self.store = store

    @abstractmethod
    def run(self, task: Task, state: RunState) -> AgentResult:
        raise NotImplementedError

    def retrieve_context(self, query: str, top_k: int = 4) -> str:
        chunks = self.store.search(query, top_k=top_k)
        return "\n\n".join(
            f"Source: {chunk.source}\n{chunk.text}" for chunk in chunks
        )
