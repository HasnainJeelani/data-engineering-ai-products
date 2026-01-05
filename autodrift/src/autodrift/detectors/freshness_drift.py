from datetime import datetime, timezone
from autodrift.detectors.base import DriftDetector, DriftResult


class FreshnessDriftDetector(DriftDetector):
    def __init__(self, timestamp_column: str, max_delay_minutes: int):
        self.timestamp_column = timestamp_column
        self.max_delay_minutes = max_delay_minutes

    def detect(self, reference_df, current_df) -> DriftResult:
        if self.timestamp_column not in current_df.columns:
            return DriftResult(
                detector="freshness_drift",
                is_drift=True,
                metric=None,
                threshold=self.max_delay_minutes,
                details={
                    "error": f"Timestamp column '{self.timestamp_column}' not found"
                },
            )

        latest_ts = current_df[self.timestamp_column].max()
        now = datetime.now(timezone.utc)
        delay_minutes = (now - latest_ts).total_seconds() / 60

        return DriftResult(
            detector="freshness_drift",
            is_drift=delay_minutes > self.max_delay_minutes,
            metric=round(delay_minutes, 2),
            threshold=self.max_delay_minutes,
            details={
                "latest_timestamp": str(latest_ts),
                "delay_minutes": round(delay_minutes, 2),
            },
        )