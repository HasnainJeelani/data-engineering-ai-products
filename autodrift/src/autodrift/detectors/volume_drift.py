from autodrift.detectors.base import DriftDetector, DriftResult


class VolumeDriftDetector(DriftDetector):
    def __init__(self, threshold_pct: float = 0.2):
        self.threshold_pct = threshold_pct

    def detect(self, reference_df, current_df) -> DriftResult:
        ref_count = len(reference_df)
        cur_count = len(current_df)

        if ref_count == 0:
            delta_pct = 0.0
        else:
            delta_pct = abs(cur_count - ref_count) / ref_count

        return DriftResult(
            detector="volume_drift",
            is_drift=delta_pct > self.threshold_pct,
            metric=round(delta_pct, 4),
            threshold=self.threshold_pct,
            details={
                "reference_count": ref_count,
                "current_count": cur_count,
            },
        )