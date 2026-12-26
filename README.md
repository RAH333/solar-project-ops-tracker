# Solar Project Operations & Installation Tracker (`solar-project-ops-tracker`)

An end-to-end Python operations management tool designed for **Solar Project Coordinators** managing residential and commercial rooftop solar installations. It automates site feasibility checks, Bill of Materials (BOM) calculations, technician dispatch scheduling, and SLA bottleneck detection.

## Key Features
- **Mechanical & Structural Site Validation:** Evaluates roof load capacity, tilt angle efficiency, and shadow-free area to determine system capacity (kW).
- **Automated BOM & BOS Estimator:** Calculates required solar panels, inverter sizing, mounting structure steel weight, and DC/AC cabling.
- **Installation SLA & Bottleneck Tracker:** Flags delayed milestones (Site Survey $\rightarrow$ Net Metering $\rightarrow$ Structure Mounting $\rightarrow$ Commissioning) to prevent customer escalation.
- **Daily Field Operations Report:** Exports clean management summaries for internal teams and technicians.

## Quick Start
```bash
git clone https://github.com/RAH333/solar-project-ops-tracker.git
pip install -r requirements.txt

# python src/report_generator.py
# Run CLI daily report
python src/report_generator.py

# Launch interactive web dashboard
streamlit run app.py
```
```
# solar-project-ops-tracker
rooftop solar installation tracking, site survey validation, material/BOS estimation, technician scheduling, and SLA monitoring
solar-project-ops-tracker/
├── .gitignore
├── README.md
├── requirements.txt
├── app.py                  <-- New interactive Streamlit dashboard
├── data/
│   ├── sample_sites.csv
│   └── bom_rates.json
└── src/
    ├── __init__.py
    ├── site_survey.py
    ├── scheduler.py
    └── report_generator.py
```
