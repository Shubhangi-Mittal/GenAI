from __future__ import annotations

from collections.abc import Iterable

from app.agents.analyst import AnalystAgent
from app.agents.manager import ManagerAgent
from app.agents.search import SearchAgent
from app.agents.visualization import VisualizationAgent
from app.config import DatasetConfig
from app.llm import LLMBackend, StubLLM
from app.models import Event, EventType, RunState
from app.outputs.presentation import build_slide_outline
from app.rag.ingest import build_store


class AnalyticsRuntime:
    def __init__(self, dataset: DatasetConfig, llm: LLMBackend | None = None) -> None:
        self.dataset = dataset
        self.store = build_store(dataset.data_paths)
        self.llm = llm or StubLLM()
        self.manager = ManagerAgent()
        self.agents = {
            "Analyst": AnalystAgent(self.llm, self.store),
            "Search": SearchAgent(self.llm, self.store),
            "Visualization": VisualizationAgent(self.llm, self.store),
        }

    def start_run(self, user_prompt: str) -> RunState:
        return RunState(
            dataset_id=self.dataset.dataset_id,
            business_goal=self.dataset.business_goal,
            user_prompt=user_prompt,
        )

    def execute(self, state: RunState) -> Iterable[Event]:
        start_event = Event(
            type=EventType.SYSTEM,
            sender="System",
            content=f"Starting run for dataset '{self.dataset.title}'.",
        )
        state.event_log.append(start_event)
        yield start_event

        for task in self.manager.create_plan(state):
            dispatch = Event(
                type=EventType.AGENT_MESSAGE,
                sender=self.manager.name,
                content=f"Routing task to {task.agent_name}: {task.objective}",
            )
            state.event_log.append(dispatch)
            yield dispatch

            result = self.agents[task.agent_name].run(task, state)
            state.artifacts.update(result.artifacts)
            state.working_memory[result.agent_name] = result.summary

            agent_event = Event(
                type=EventType.AGENT_MESSAGE,
                sender=result.agent_name,
                content=result.summary,
                metadata=result.artifacts,
            )
            state.event_log.append(agent_event)
            yield agent_event

        state.pending_checkpoint = "user_review"
        checkpoint = Event(
            type=EventType.CHECKPOINT,
            sender=self.manager.name,
            content=self.manager.build_checkpoint_prompt(state),
            metadata={"checkpoint_id": state.pending_checkpoint},
        )
        state.event_log.append(checkpoint)
        yield checkpoint

    def apply_user_feedback(self, state: RunState, feedback: str) -> Iterable[Event]:
        feedback_event = Event(
            type=EventType.USER_INPUT,
            sender="User",
            content=feedback,
        )
        state.event_log.append(feedback_event)
        yield feedback_event

        state.user_prompt = f"{state.user_prompt}\nFollow-up request: {feedback}"
        state.pending_checkpoint = None
        for event in self.execute(state):
            yield event

    def finalize(self, state: RunState) -> Event:
        outline = build_slide_outline(state)
        deliverable = Event(
            type=EventType.DELIVERABLE,
            sender=self.manager.name,
            content="Executive narrative and slide outline are ready.",
            metadata={"slide_outline": outline, "artifacts": state.artifacts},
        )
        state.event_log.append(deliverable)
        return deliverable
