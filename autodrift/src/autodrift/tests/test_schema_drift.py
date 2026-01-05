import pandas as pd
from autodrift.detectors.schema_drift import SchemaDriftDetector


def test_schema_drift_detected():
    ref = pd.DataFrame({"a": [1], "b": [2]})
    cur = pd.DataFrame({"a": [1], "b": [2], "c": [3]})

    detector = SchemaDriftDetector(allow_new_columns=False)
    result = detector.detect(ref, cur)

    assert result.is_drift is True