from pathlib import Path
import pandas as pd
from site_survey import SiteSurveyAnalyzer
from scheduler import OperationsScheduler


def generate_daily_ops_report(
    sites_csv: str = "data/sample_sites.csv",
    config_json: str = "data/bom_rates.json",
    output_csv: str = "output/daily_coordinator_report.csv",
) -> None:
    df = pd.read_csv(sites_csv)
    survey_tool = SiteSurveyAnalyzer(config_json)
    scheduler = OperationsScheduler(config_json)

    # Compute engineering BOM for each project site
    specs_list = [
        survey_tool.calculate_system_specs(row["shadow_free_sqft"], row["roof_type"])
        for _, row in df.iterrows()
    ]
    specs_df = pd.DataFrame(specs_list)

    # Combine site records with engineering calculations and SLA audit
    enriched_df = pd.concat([df, specs_df], axis=1)
    final_report = scheduler.audit_pipeline(enriched_df)

    # Save report
    out_path = Path(output_csv)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    final_report.to_csv(out_path, index=False)

    # Print Coordinator Console Summary
    print("=" * 65)
    print("SOLAR PROJECT COORDINATOR - DAILY OPERATIONS BRIEFING")
    print("=" * 65)
    print(f"Total Active Sites      : {len(final_report)}")
    print(f"Total Pipeline Capacity : {final_report['recommended_kw'].sum():.2f} kW")
    print(f"Total Mounting Steel    : {final_report['structure_steel_kg'].sum():.1f} kg")
    print("-" * 65)
    print("PRIORITY ACTION ITEMS (SLA BREACHES):")
    breaches = final_report[final_report["sla_health"].str.contains("BREACH")]
    for _, site in breaches.iterrows():
        print(
            f" -> [{site['site_id']}] {site['customer_name']} ({site['city']}) | "
            f"Stage: {site['current_stage']} | Overdue by {site['days_variance']} day(s) | "
            f"Tech: {site['assigned_technician']}"
        )
    print("=" * 65)
    print(f"Full report exported to: {out_path}")


if __name__ == "__main__":
    generate_daily_ops_report()
