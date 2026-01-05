from pydantic import BaseModel
from typing import Optional


class DriftRequest(BaseModel):
    reference_path: str
    current_path: str
    config_path: Optional[str] = "configs/autodrift.yaml"
    dataset_name: Optional[str] = "unknown_dataset"