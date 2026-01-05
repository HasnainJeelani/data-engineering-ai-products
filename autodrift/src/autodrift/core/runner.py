from datetime import datetime
import pandas as pd
import yaml
import os
from autodrift.detectors.schema_drift import SchemaDriftDetector
from autodrift.detectors.null_drift import NullRateDriftDetector
from autodrift.detectors.volume_drift import VolumeDriftDetector
from autodrift.detectors.freshness_drift import FreshnessDriftDetector
from autodrift.core.events import DriftEvent


def load_config(config_path: str) -> dict:
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


def run_autodrift(
    reference_path: str,
    current_path: str,
    config_path: str,
    dataset_name: str = "unknown_dataset",
) -> DriftEvent:
    # -------------------------
    # Load data
    # -------------------------
    reference_df = pd.read_parquet(reference_path)
    current_df = pd.read_parquet(current_path)

    # -------------------------
    # Load config
    # -------------------------
    config = load_config(config_path)

    # -------------------------
    # Initialize detectors
    # -------------------------
    detectors = [
        SchemaDriftDetector(**config["schema_drift"]),
        NullRateDriftDetector(**config["null_rate_drift"]),
        VolumeDriftDetector(**config["volume_drift"]),
        FreshnessDriftDetector(**config["freshness_drift"]),
    ]

    # -------------------------
    # Run drift detection
    # -------------------------
    results = []
    for detector in detectors:
        result = detector.detect(reference_df, current_df)
        results.append(result)

    # -------------------------
    # Return structured event
    # -------------------------
    return DriftEvent(
        dataset=dataset_name,
        run_ts=datetime.utcnow(),
        results=results,
    )