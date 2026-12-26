import json
import math
from pathlib import Path


class SiteSurveyAnalyzer:
    """Calculates feasible kW capacity and mechanical BOM from site survey inputs."""

    def __init__(self, config_path: str = "data/bom_rates.json"):
        with open(Path(config_path), "r", encoding="utf-8") as f:
            self.specs = json.load(f)

    def calculate_system_specs(self, shadow_free_sqft: float, roof_type: str) -> dict:
        if shadow_free_sqft <= 0:
            raise ValueError("Shadow-free area must be greater than zero.")

        feasible_kw = round(shadow_free_sqft / self.specs["area_per_kw_sqft"], 2)
        panel_count = math.ceil((feasible_kw * 1000) / self.specs["panel_wattage_wp"])
        actual_kw = round((panel_count * self.specs["panel_wattage_wp"]) / 1000, 2)

        # Metal sheds require slightly lower structure steel than elevated RCC structures
        steel_factor = 0.65 if roof_type.lower() == "metal shed" else 1.0
        steel_weight_kg = round(
            actual_kw * self.specs["structure_steel_kg_per_kw"] * steel_factor, 1
        )
        dc_cable_m = round(actual_kw * self.specs["dc_cable_meters_per_kw"], 1)

        return {
            "recommended_kw": actual_kw,
            "panel_count": panel_count,
            "structure_steel_kg": steel_weight_kg,
            "dc_cable_meters": dc_cable_m,
            "ac_cable_meters": self.specs["ac_cable_meters_base"],
        }
