from app.config import load_dataset_config
from app.models import EventType
from app.orchestration.runtime import AnalyticsRuntime


def test_runtime_emits_checkpoint() -> None:
    dataset = load_dataset_config("ad_revenue")
    runtime = AnalyticsRuntime(dataset)
    state = runtime.start_run("Explain the biggest risks and opportunities.")
    events = list(runtime.execute(state))

    assert events
    assert events[-1].type == EventType.CHECKPOINT


def test_finalize_returns_outline() -> None:
    dataset = load_dataset_config("customer_spend")
    runtime = AnalyticsRuntime(dataset)
    state = runtime.start_run("Build an executive storyline.")
    list(runtime.execute(state))
    final_event = runtime.finalize(state)

    outline = final_event.metadata["slide_outline"]
    assert len(outline) == 3
