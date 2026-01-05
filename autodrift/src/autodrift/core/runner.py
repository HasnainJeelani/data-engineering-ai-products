import pandas as pd

from autodrift.core.engine import AutoDriftEngine
from autodrift.detectors.schema_drift import SchemaDriftDetector
from autodrift.detectors.null_drift import NullRateDriftDetector
from autodrift.utils.config import load_config
from autodrift.detectors.volume_drift import VolumeDriftDetector
from autodrift.detectors.freshness_drift import FreshnessDriftDetector

def run_autodrift(reference_path: str, current_path: str, config_path: str):
    config = load_config(config_path)

    reference_df = pd.read_parquet(reference_path)
    current_df = pd.read_parquet(current_path)

    detectors = [
        SchemaDriftDetector(**config["schema_drift"]),
        NullRateDriftDetector(**config["null_rate_drift"]),
        VolumeDriftDetector(**config["volume_drift"]),
        FreshnessDriftDetector(**config["freshness_drift"]),
    ]

    engine = AutoDriftEngine(detectors)
    results = engine.run(reference_df, current_df)

    return results