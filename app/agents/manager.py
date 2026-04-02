from __future__ import annotations

from app.models import RunState, Task


class ManagerAgent:
    name = "Manager"

    def create_plan(self, state: RunState) -> list[Task]:
        prompt = state.user_prompt or state.business_goal
        return [
            Task(
                agent_name="Analyst",
                objective=f"Profile the dataset and answer the business goal: {prompt}",
            ),
            Task(
                agent_name="Search",
                objective=f"Retrieve evidence, assumptions, and supporting context for: {prompt}",
            ),
            Task(
                agent_name="Visualization",
                objective=f"Create chart and slide recommendations for: {prompt}",
            ),
        ]

    def build_checkpoint_prompt(self, state: RunState) -> str:
        return (
            "Checkpoint reached. Review the current insights, ask follow-up "
            "questions, request drill-downs, or approve final packaging."
        )
