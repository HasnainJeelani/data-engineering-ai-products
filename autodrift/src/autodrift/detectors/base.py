from abc import ABC, abstractmethod
from pydantic import BaseModel


class DriftResult(BaseModel):
    detector: str
    is_drift: bool
    metric: float
    threshold: float
    details: dict = {}


class DriftDetector(ABC):
    @abstractmethod
    def detect(self, reference_df, current_df) -> DriftResult:
        pass