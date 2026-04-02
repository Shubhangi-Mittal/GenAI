from __future__ import annotations

from app.agents.base import BaseAgent
from app.models import AgentResult, RunState, Task


class SearchAgent(BaseAgent):
    name = "Search"
    role_prompt = (
        "You are a retrieval specialist. Find the most relevant evidence from the "
        "knowledge base and summarize source-grounded support."
    )

    def run(self, task: Task, state: RunState) -> AgentResult:
        context = self.retrieve_context(task.objective, top_k=6)
        sources = self.store.search(task.objective, top_k=6)
        summary = self.llm.generate(
            system_prompt=self.role_prompt,
            user_prompt=task.objective,
            context=context,
        )
        return AgentResult(
            agent_name=self.name,
            summary=summary,
            artifacts={
                "evidence_summary": summary,
                "sources": [chunk.source for chunk in sources],
            },
        )
