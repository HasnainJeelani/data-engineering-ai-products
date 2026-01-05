from datetime import datetime
from pydantic import BaseModel
from typing import List
from autodrift.detectors.base import DriftResult


class DriftEvent(BaseModel):
    dataset: str
    run_ts: datetime
    results: List[DriftResult]