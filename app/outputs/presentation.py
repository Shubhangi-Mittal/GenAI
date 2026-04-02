from __future__ import annotations

from app.models import RunState


def build_slide_outline(state: RunState) -> list[dict[str, str]]:
    return [
        {
            "title": "Executive Summary",
            "body": str(state.artifacts.get("analysis_notes", "Summarize the key outcome.")),
        },
        {
            "title": "Key Evidence",
            "body": str(state.artifacts.get("evidence_summary", "List strongest supporting evidence.")),
        },
        {
            "title": "Recommended Visuals",
            "body": str(state.artifacts.get("visual_narrative", "Describe charts and the story arc.")),
        },
    ]
