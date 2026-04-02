from __future__ import annotations

import json
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, StreamingResponse
from pydantic import BaseModel

from app.config import load_dataset_config
from app.orchestration.runtime import AnalyticsRuntime


app = FastAPI(title="Multi-Agent Analytics")
STATIC_HTML = Path(__file__).resolve().parent / "static" / "index.html"
RUNS: dict[str, tuple[AnalyticsRuntime, object]] = {}


class RunRequest(BaseModel):
    dataset_id: str
    prompt: str


def format_sse(payload: dict) -> str:
    return f"data: {json.dumps(payload)}\n\n"


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return STATIC_HTML.read_text(encoding="utf-8")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/runs/stream")
def stream_run(request: RunRequest) -> StreamingResponse:
    dataset = load_dataset_config(request.dataset_id)
    runtime = AnalyticsRuntime(dataset)
    state = runtime.start_run(request.prompt)
    RUNS["latest"] = (runtime, state)

    def event_stream():
        for event in runtime.execute(state):
            yield format_sse(
                {
                    "type": event.type.value,
                    "sender": event.sender,
                    "content": event.content,
                    "metadata": event.metadata,
                }
            )

    return StreamingResponse(event_stream(), media_type="text/event-stream")


class FeedbackRequest(BaseModel):
    feedback: str


@app.post("/runs/latest/feedback")
def apply_feedback(request: FeedbackRequest) -> StreamingResponse:
    runtime, state = RUNS["latest"]

    def event_stream():
        for event in runtime.apply_user_feedback(state, request.feedback):
            yield format_sse(
                {
                    "type": event.type.value,
                    "sender": event.sender,
                    "content": event.content,
                    "metadata": event.metadata,
                }
            )

    return StreamingResponse(event_stream(), media_type="text/event-stream")


@app.post("/runs/latest/finalize")
def finalize() -> dict:
    runtime, state = RUNS["latest"]
    event = runtime.finalize(state)
    return {
        "type": event.type.value,
        "sender": event.sender,
        "content": event.content,
        "metadata": event.metadata,
    }
