from typing import List
from autodrift.detectors.base import DriftDetector
from autodrift.utils.logger import get_logger

logger = get_logger(__name__)


class AutoDriftEngine:
    def __init__(self, detectors: List[DriftDetector]):
        self.detectors = detectors

    def run(self, reference_df, current_df):
        drift_results = []

        for detector in self.detectors:
            result = detector.detect(reference_df, current_df)
            drift_results.append(result)

            if result.is_drift:
                logger.warning(f"Drift detected: {result}")

        return drift_results