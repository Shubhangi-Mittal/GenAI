from __future__ import annotations

from app.agents.base import BaseAgent
from app.models import AgentResult, RunState, Task


class AnalystAgent(BaseAgent):
    name = "Analyst"
    role_prompt = (
        "You are a data analyst. Profile the data, identify trends, anomalies, "
        "metrics, and answer the business question using retrieved evidence."
    )

    def run(self, task: Task, state: RunState) -> AgentResult:
        context = self.retrieve_context(task.objective)
        summary = self.llm.generate(
            system_prompt=self.role_prompt,
            user_prompt=task.objective,
            context=context,
        )
        artifacts = {
            "analysis_notes": summary,
            "candidate_metrics": [
                "growth_rate",
                "segment_performance",
                "top_drivers",
            ],
        }
        return AgentResult(agent_name=self.name, summary=summary, artifacts=artifacts)
