from autodrift.detectors.base import DriftDetector, DriftResult


class NullRateDriftDetector(DriftDetector):
    def __init__(self, threshold: float = 0.1):
        self.threshold = threshold

    def detect(self, reference_df, current_df) -> DriftResult:
        ref_null_rate = reference_df.isnull().mean().mean()
        cur_null_rate = current_df.isnull().mean().mean()

        delta = cur_null_rate - ref_null_rate

        return DriftResult(
            detector="null_rate_drift",
            is_drift=delta > self.threshold,
            metric=round(delta, 4),
            threshold=self.threshold,
            details={
                "reference_null_rate": float(ref_null_rate),
                "current_null_rate": float(cur_null_rate),
            },
        )