import json
from pathlib import Path
import pandas as pd


class OperationsScheduler:
    """Monitors installation stages against SLA timelines and flags field bottlenecks."""

    def __init__(self, config_path: str = "data/bom_rates.json"):
        with open(Path(config_path), "r", encoding="utf-8") as f:
            self.sla_limits = json.load(f)["sla_days"]

    def evaluate_sla(self, row: pd.Series) -> tuple[str, int]:
        stage = row["current_stage"]
        days = int(row["days_in_stage"])
        limit = self.sla_limits.get(stage, 5)

        if days > limit:
            return "SLA BREACH - ESCALATE", days - limit
        elif days == limit:
            return "DUE TODAY", 0
        return "ON SCHEDULE", limit - days

    def audit_pipeline(self, df: pd.DataFrame) -> pd.DataFrame:
        results = df.apply(self.evaluate_sla, axis=1)
        df["sla_health"] = [r[0] for r in results]
        df["days_variance"] = [r[1] for r in results]
        return df
