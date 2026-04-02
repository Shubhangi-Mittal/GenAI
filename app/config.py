from __future__ import annotations

import json
from pathlib import Path

from pydantic import BaseModel, Field


ROOT = Path(__file__).resolve().parent.parent
DATASET_CONFIG_DIR = ROOT / "config" / "datasets"


class DatasetConfig(BaseModel):
    dataset_id: str
    title: str
    business_goal: str
    data_paths: list[str] = Field(default_factory=list)
    key_questions: list[str] = Field(default_factory=list)
    target_audience: str = "Executive leadership"
    checkpoint_policy: list[str] = Field(default_factory=list)


def load_dataset_config(dataset_id: str) -> DatasetConfig:
    config_path = DATASET_CONFIG_DIR / f"{dataset_id}.json"
    with config_path.open("r", encoding="utf-8") as file:
        payload = json.load(file)
    return DatasetConfig.model_validate(payload)
