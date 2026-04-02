from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class EventType(str, Enum):
    SYSTEM = "system"
    AGENT_MESSAGE = "agent_message"
    CHECKPOINT = "checkpoint"
    USER_INPUT = "user_input"
    DELIVERABLE = "deliverable"


@dataclass(slots=True)
class Event:
    type: EventType
    sender: str
    content: str
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class Task:
    agent_name: str
    objective: str
    context: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class AgentResult:
    agent_name: str
    summary: str
    artifacts: dict[str, Any] = field(default_factory=dict)
    needs_human_review: bool = False


@dataclass(slots=True)
class RunState:
    dataset_id: str
    business_goal: str
    user_prompt: str
    working_memory: dict[str, Any] = field(default_factory=dict)
    artifacts: dict[str, Any] = field(default_factory=dict)
    event_log: list[Event] = field(default_factory=list)
    pending_checkpoint: str | None = None
