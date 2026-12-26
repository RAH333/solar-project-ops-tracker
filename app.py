import streamlit as st
import pandas as pd
from src.site_survey import SiteSurveyAnalyzer
from src.scheduler import OperationsScheduler

st.set_page_config(
    page_title="Solar Project Coordinator Dashboard",
    layout="wide",
)

st.title("Solar Project Operations & Installation Tracker")
st.caption("Rooftop Solar Feasibility, Mechanical BOM Estimation & Field SLA Monitoring")

# Initialize engineering and scheduling engines
survey_tool = SiteSurveyAnalyzer("data/bom_rates.json")
scheduler = OperationsScheduler("data/bom_rates.json")

# Load and process pipeline data
df = pd.read_csv("data/sample_sites.csv")
specs_df = pd.DataFrame(
    [
        survey_tool.calculate_system_specs(row["shadow_free_sqft"], row["roof_type"])
        for _, row in df.iterrows()
    ]
)
pipeline_df = scheduler.audit_pipeline(pd.concat([df, specs_df], axis=1))

# Sidebar: Live Site Survey & BOM Calculator
st.sidebar.header("New Site Survey Estimator")
roof_area = st.sidebar.number_input("Shadow-Free Area (sq. ft.)", min_value=100, max_value=5000, value=500, step=50)
roof_type = st.sidebar.selectbox("Roof Structure Type", ["RCC Flat", "Metal Shed"])

calc = survey_tool.calculate_system_specs(roof_area, roof_type)
st.sidebar.subheader("Estimated System & BOM")
st.sidebar.metric("Recommended Capacity", f"{calc['recommended_kw']} kW")
st.sidebar.write(f"**Solar Panels (540 Wp):** {calc['panel_count']} nos.")
st.sidebar.write(f"**Mounting Structure Steel:** {calc['structure_steel_kg']} kg")
st.sidebar.write(f"**DC / AC Cabling:** {calc['dc_cable_meters']} m / {calc['ac_cable_meters']} m")

# Top KPI Summary
col1, col2, col3, col4 = st.columns(4)
breach_count = pipeline_df["sla_health"].str.contains("BREACH").sum()

col1.metric("Active Installation Sites", len(pipeline_df))
col2.metric("Total Pipeline Capacity", f"{pipeline_df['recommended_kw'].sum():.2f} kW")
col3.metric("Total Mounting Steel", f"{pipeline_df['structure_steel_kg'].sum():.1f} kg")
col4.metric("SLA Breaches (Action Needed)", int(breach_count))

st.divider()

# Filter by City or SLA Status
filter_col1, filter_col2 = st.columns(2)
selected_city = filter_col1.multiselect(
    "Filter by City", options=pipeline_df["city"].unique(), default=list(pipeline_df["city"].unique())
)
selected_health = filter_col2.multiselect(
    "Filter by SLA Status", options=pipeline_df["sla_health"].unique(), default=list(pipeline_df["sla_health"].unique())
)

filtered_df = pipeline_df[
    (pipeline_df["city"].isin(selected_city)) & (pipeline_df["sla_health"].isin(selected_health))
]

st.subheader("Live Installation Pipeline & Technician Allocation")
st.dataframe(filtered_df, use_container_width=True, hide_index=True)

# Download CSV button for daily coordination sync
csv_export = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download Filtered Operations Report (CSV)",
    data=csv_export,
    file_name="solar_coordinator_daily_report.csv",
    mime="text/csv",
)
