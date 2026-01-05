from abc import ABC, abstractmethod
from pydantic import BaseModel


from pydantic import BaseModel
from typing import Optional, Dict, Any


class DriftResult(BaseModel):
    detector: str
    is_drift: bool
    metric: Optional[float] = None
    threshold: Optional[float] = None
    details: Dict[str, Any]


class DriftDetector(ABC):
    @abstractmethod
    def detect(self, reference_df, current_df) -> DriftResult:
        pass