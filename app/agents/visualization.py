from __future__ import annotations

from app.agents.base import BaseAgent
from app.models import AgentResult, RunState, Task


class VisualizationAgent(BaseAgent):
    name = "Visualization"
    role_prompt = (
        "You are a data visualization specialist. Convert findings into chart "
        "recommendations, slide flow, and executive-friendly visual narratives."
    )

    def run(self, task: Task, state: RunState) -> AgentResult:
        context = self.retrieve_context(task.objective)
        summary = self.llm.generate(
            system_prompt=self.role_prompt,
            user_prompt=task.objective,
            context=context,
        )
        artifacts = {
            "chart_specs": [
                {
                    "title": "Trend over time",
                    "chart_type": "line",
                    "x": "date",
                    "y": "primary_metric",
                },
                {
                    "title": "Segment comparison",
                    "chart_type": "bar",
                    "x": "segment",
                    "y": "value",
                },
            ],
            "visual_narrative": summary,
        }
        return AgentResult(agent_name=self.name, summary=summary, artifacts=artifacts)
