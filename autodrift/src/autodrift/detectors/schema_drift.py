from autodrift.detectors.base import DriftDetector, DriftResult


class SchemaDriftDetector(DriftDetector):
    def __init__(self, allow_new_columns: bool = False):
        self.allow_new_columns = allow_new_columns

    def detect(self, reference_df, current_df) -> DriftResult:
        ref_schema = {col: dtype for col, dtype in reference_df.dtypes.items()}
        cur_schema = {col: dtype for col, dtype in current_df.dtypes.items()}

        removed_cols = set(ref_schema) - set(cur_schema)
        added_cols = set(cur_schema) - set(ref_schema)

        type_changes = {
            col: (ref_schema[col], cur_schema[col])
            for col in ref_schema.keys() & cur_schema.keys()
            if ref_schema[col] != cur_schema[col]
        }

        is_drift = bool(removed_cols or type_changes or (added_cols and not self.allow_new_columns))

        return DriftResult(
            detector="schema_drift",
            is_drift=is_drift,
            metric=len(removed_cols) + len(type_changes),
            threshold=0,
            details={
                "removed_columns": list(removed_cols),
                "added_columns": list(added_cols),
                "type_changes": {k: [str(v[0]), str(v[1])] for k, v in type_changes.items()},
            },
        )