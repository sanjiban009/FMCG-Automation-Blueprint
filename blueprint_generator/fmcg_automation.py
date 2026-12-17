#!/usr/bin/env python3
"""
FMCG Automation Blueprint & Prompt Generator
=============================================

Generates a complete automation plan for an FMCG (Fast-Moving Consumer Goods)
company: every department, the process to automate, how it works step by step,
data needed, tools, KPIs, expected impact, effort, priority, and a ready-to-use
AI prompt for each automation.

Outputs:
  * FMCG_Automation_Blueprint.md  - full human-readable plan
  * fmcg_prompts.json             - every AI prompt, machine-readable
  * fmcg_automation_backlog.csv   - prioritised backlog (open in Excel)

Usage:
  python3 fmcg_automation.py
  python3 fmcg_automation.py --company "Sunrise Foods" --region "India" \
      --categories "biscuits, snacks, beverages" --revenue "INR 800 Cr" \
      --erp "SAP S/4HANA" --distributors 450 --outlets 120000
  python3 fmcg_automation.py --department "Sales"     # one department only
  python3 fmcg_automation.py --list                   # list departments

Standard library only - no installs needed.
"""

from __future__ import annotations

import argparse
import csv
import json
from dataclasses import dataclass, field, asdict
from datetime import date
from pathlib import Path


# --------------------------------------------------------------------------- #
# Company profile - every prompt is tailored with these values
# --------------------------------------------------------------------------- #
@dataclass
class CompanyProfile:
    name: str = "Acme Consumer Products"
    region: str = "India"
    categories: str = "packaged foods, beverages, personal care, home care"
    revenue: str = "INR 500 Cr"
    erp: str = "SAP S/4HANA"
    distributors: int = 300
    outlets: int = 80000
    plants: int = 3
    warehouses: int = 12
    skus: int = 650
    channels: str = "General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa"

    def context(self) -> str:
        return (
            f"Company: {self.name} | Region: {self.region} | Categories: {self.categories} | "
            f"Annual revenue: {self.revenue} | ERP: {self.erp} | Plants: {self.plants} | "
            f"Warehouses: {self.warehouses} | Active SKUs: {self.skus} | "
            f"Distributors: {self.distributors} | Retail outlets: {self.outlets} | "
            f"Channels: {self.channels}"
        )


# --------------------------------------------------------------------------- #
# Automation use case model
# --------------------------------------------------------------------------- #
@dataclass
class UseCase:
    id: str
    title: str
    problem: str
    solution: str
    workflow: list[str]
    data_inputs: list[str]
    tools: list[str]
    python_stack: list[str]
    kpis: list[str]
    impact: str
    effort: str          # Low / Medium / High
    timeline_weeks: int
    value: int           # 1-5 business value
    feasibility: int     # 1-5 ease of delivery
    risks: list[str]
    prompt_role: str
    prompt_task: str
    prompt_output: str

    @property
    def priority_score(self) -> int:
        return self.value * self.feasibility

    @property
    def priority(self) -> str:
        s = self.priority_score
        return "P1 - Quick win" if s >= 16 else "P2 - Strategic" if s >= 10 else "P3 - Later"

    def build_prompt(self, company: CompanyProfile) -> str:
        return (
            f"ROLE: {self.prompt_role}\n\n"
            f"CONTEXT: {company.context()}\n"
            f"Problem today: {self.problem}\n\n"
            f"TASK: {self.prompt_task}\n\n"
            f"INPUT DATA AVAILABLE: {', '.join(self.data_inputs)}.\n\n"
            f"CONSTRAINTS: Be specific to FMCG in {company.region}; state assumptions; "
            f"flag data gaps; keep human approval for financial or customer-facing actions; "
            f"comply with local tax, labelling and data-privacy law.\n\n"
            f"OUTPUT FORMAT: {self.prompt_output}"
        )


@dataclass
class Department:
    name: str
    objective: str
    use_cases: list[UseCase] = field(default_factory=list)


# --------------------------------------------------------------------------- #
# Knowledge base: departments and automation use cases
# --------------------------------------------------------------------------- #
def build_departments() -> list[Department]:
    D: list[Department] = []

    # 1. Demand planning --------------------------------------------------- #
    D.append(Department("Demand Planning & Forecasting",
        "Predict demand by SKU x location x week to cut stock-outs and excess stock.", [
        UseCase("DP-01", "AI Demand Forecasting (SKU x Depot x Week)",
            "Forecasts built in Excel from last year's sales; 35-50% error; frequent stock-outs and expiries.",
            "Machine-learning forecast that blends sales history, promotions, seasonality, festivals, weather and price changes.",
            ["Extract 3 years of secondary + primary sales from ERP/DMS nightly",
             "Clean data: fill gaps, remove stock-out-suppressed demand, tag promotions",
             "Add external signals: festival calendar, weather, price changes, competitor activity",
             "Train models per SKU cluster (LightGBM / Prophet) and back-test",
             "Publish weekly forecast to planners' dashboard with confidence bands",
             "Planner overrides captured with reason codes; model learns from overrides",
             "Push approved forecast to ERP as the demand plan"],
            ["Primary & secondary sales", "Promotion calendar", "Price list history",
             "Festival/holiday calendar", "Weather data", "Stock-out logs"],
            ["ERP / DMS", "Data warehouse (BigQuery/Snowflake/Postgres)", "Power BI / Tableau", "Airflow"],
            ["pandas", "lightgbm", "prophet / statsforecast", "scikit-learn", "sqlalchemy", "airflow"],
            ["Forecast accuracy (1 - WMAPE)", "Forecast bias", "Stock-out %", "Days of inventory"],
            "Forecast error down 20-35%; inventory down 10-20%; stock-outs down 30%.",
            "High", 16, 5, 3,
            ["Poor data quality", "Planner distrust of 'black box'", "New-launch SKUs with no history"],
            "You are a senior FMCG demand-planning data scientist.",
            "Design an end-to-end demand forecasting automation: data pipeline, feature list, model choice per SKU segment (fast/slow/new/seasonal), back-testing approach, override workflow and Python code skeleton for training and weekly scoring.",
            "1) Architecture summary 2) Feature table 3) Model strategy by SKU segment 4) Python code skeleton 5) KPI dashboard spec 6) 16-week rollout plan."),
        UseCase("DP-02", "Automated S&OP Pack",
            "Monthly S&OP deck takes analysts 5-6 days of copy-paste from 8 reports.",
            "Script assembles demand, supply, inventory and financial gap analysis into a standard S&OP pack automatically.",
            ["Pull forecast, capacity, inventory and budget data on day 1 of the month",
             "Compute demand-vs-supply gaps and revenue-at-risk by brand",
             "Generate charts and an AI-written executive summary",
             "Email the pack and create action items in the tracker"],
            ["Demand plan", "Production capacity", "Inventory", "Budget / AOP"],
            ["Data warehouse", "Power BI", "Email / Teams", "LLM API"],
            ["pandas", "matplotlib", "python-pptx", "jinja2"],
            ["Pack preparation time", "S&OP decision closure rate"],
            "Prep time from 5 days to 2 hours.", "Medium", 6, 4, 4,
            ["Wrong numbers if source definitions differ"],
            "You are an FMCG S&OP process lead.",
            "Write the structure and automation logic for a monthly S&OP pack: sections, metrics, gap rules, and an executive summary template the AI fills each month.",
            "Section list, metric definitions, exception rules, and a fill-in executive summary template."),
    ]))

    # 2. Procurement -------------------------------------------------------- #
    D.append(Department("Procurement & Sourcing",
        "Buy raw and packaging material at the best total cost with no supply gaps.", [
        UseCase("PR-01", "Automated Purchase Requisition to PO",
            "Buyers manually create POs from MRP output; 2-3 day delay and keying errors.",
            "MRP shortages auto-convert to POs for contracted items within rules; exceptions go to buyers.",
            ["Run MRP nightly", "Match shortage to rate contract and approved vendor",
             "Auto-create PO if within price/quantity tolerance", "Send PO to vendor portal / email",
             "Route exceptions (new vendor, price > contract) to buyer for approval"],
            ["MRP output", "Rate contracts", "Vendor master", "Lead times"],
            ["ERP (MM module)", "RPA (UiPath/Power Automate)", "Vendor portal"],
            ["pandas", "pyrfc / ERP REST API", "smtplib"],
            ["PO cycle time", "% touchless POs", "Material shortages"],
            "70% touchless POs; PO cycle time from 3 days to same day.", "Medium", 8, 4, 4,
            ["Wrong master data creates wrong POs"],
            "You are an FMCG procurement automation architect.",
            "Design touchless PR-to-PO rules: eligibility criteria, tolerances, approval matrix, exception handling and audit trail.",
            "Rule table, approval matrix, exception flow, and control checklist."),
        UseCase("PR-02", "Commodity Price Intelligence",
            "Price moves in sugar, palm oil, wheat, PET and corrugate surprise the business.",
            "Daily scraping of commodity indices + AI summary with buy/hold signals and margin impact.",
            ["Fetch commodity prices daily from approved data feeds",
             "Compute trends, volatility and 30/60/90-day outlook",
             "Translate into cost-per-SKU impact via BOM", "Send weekly buy-timing brief to procurement head"],
            ["Commodity price feeds", "BOM", "Consumption plan", "Open contracts"],
            ["Market data feeds", "Data warehouse", "LLM API"],
            ["pandas", "requests", "statsmodels"],
            ["Purchase price variance", "Savings vs. market average"],
            "1-3% saving on key commodities.", "Medium", 6, 4, 3,
            ["Treat as decision support, not trading advice"],
            "You are a commodity cost analyst for an FMCG manufacturer.",
            "Build the weekly commodity brief: price trend for each key input, BOM-weighted cost impact by brand, risks, and suggested buying approach for procurement to review.",
            "Table of commodities with trend and impact, top 3 risks, and suggested actions for human review."),
        UseCase("PR-03", "Supplier Risk & Performance Scorecard",
            "Supplier issues found only after a line stops.",
            "Auto-scorecard on OTIF, quality rejections, price, and risk news alerts.",
            ["Pull GRN, QC and PO data", "Score OTIF, quality, cost, responsiveness",
             "Scan news for supplier risk (fire, strike, insolvency)", "Publish monthly scorecard and alerts"],
            ["GRN data", "QC results", "PO history", "News feeds"],
            ["ERP", "Power BI", "LLM API"],
            ["pandas", "requests", "plotly"],
            ["Supplier OTIF", "Rejection PPM", "Single-source exposure"],
            "Fewer line stoppages; stronger negotiation data.", "Low", 4, 4, 5,
            ["False alarms from news"],
            "You are a supplier quality and risk manager.",
            "Define a weighted supplier scorecard and risk-alert rules for raw and packaging material suppliers.",
            "Scorecard weights, rating bands, alert triggers, and monthly review template."),
    ]))

    # 3. Manufacturing ------------------------------------------------------ #
    D.append(Department("Manufacturing & Production",
        "Maximise OEE, minimise downtime, waste and changeover time.", [
        UseCase("MF-01", "Real-time OEE Monitoring",
            "OEE calculated manually at shift end; losses not visible in time.",
            "IoT sensors/PLC data feed a live OEE dashboard with loss-reason capture and alerts.",
            ["Connect PLCs via OPC-UA / MQTT gateway", "Capture run, stop, speed and reject counts",
             "Operator tablet for downtime reason codes", "Live dashboard + alert when OEE < target",
             "Daily loss Pareto auto-emailed to plant head"],
            ["PLC signals", "Production orders", "Shift roster", "Reject counts"],
            ["IIoT gateway", "MES", "Grafana / Power BI", "Time-series DB (InfluxDB)"],
            ["asyncua / paho-mqtt", "pandas", "fastapi"],
            ["OEE %", "Availability", "Performance", "Quality rate", "MTBF / MTTR"],
            "OEE up 5-12 points.", "High", 14, 5, 3,
            ["Legacy machines without PLC", "Shop-floor adoption"],
            "You are a manufacturing excellence (TPM) engineer for FMCG packing lines.",
            "Design a real-time OEE system for filling and packing lines: signals to capture, loss tree, reason codes, alert rules and dashboard layout.",
            "Signal list, six-big-loss tree, reason code master, alert rules, dashboard wireframe."),
        UseCase("MF-02", "Predictive Maintenance",
            "Breakdowns on critical machines cause lost production and overtime.",
            "Vibration/temperature/current sensors + anomaly models predict failure days ahead.",
            ["Fit sensors on critical assets", "Stream data to time-series DB",
             "Train anomaly models on normal behaviour", "Raise maintenance work order automatically on anomaly"],
            ["Sensor data", "Maintenance history", "Asset master"],
            ["Sensors", "CMMS / SAP PM", "Time-series DB"],
            ["scikit-learn (IsolationForest)", "pandas", "numpy"],
            ["Unplanned downtime hours", "MTBF", "Maintenance cost"],
            "Unplanned downtime down 25-40%.", "High", 16, 4, 2,
            ["Sensor cost", "Few failure examples to learn from"],
            "You are a reliability engineer.",
            "Create a predictive maintenance plan for critical FMCG assets (mixers, fillers, wrappers, boilers, compressors): sensors, failure modes, models, and work-order triggers.",
            "Asset criticality table, sensor plan, model approach, alert-to-work-order workflow."),
        UseCase("MF-03", "Automated Production Scheduling",
            "Schedulers spend hours juggling changeovers, allergens and material availability.",
            "Optimisation engine creates sequenced line schedules minimising changeovers.",
            ["Take demand plan, stock and material availability", "Apply line capability, allergen & changeover matrices",
             "Solve with optimiser for minimum cost/changeover", "Planner reviews and releases to MES"],
            ["Demand plan", "Changeover matrix", "Line capacity", "Material stock"],
            ["ERP PP/APS", "MES"],
            ["OR-Tools", "pulp", "pandas"],
            ["Schedule adherence", "Changeover time", "Capacity utilisation"],
            "Changeovers down 15-25%.", "High", 12, 4, 3,
            ["Constraints not documented"],
            "You are an operations research specialist in FMCG production planning.",
            "Formulate the production scheduling problem with constraints (allergen sequence, changeover, shelf life, capacity) and give a Python OR-Tools model.",
            "Mathematical formulation, constraint list, Python model, and planner review steps."),
    ]))

    # 4. Quality ------------------------------------------------------------ #
    D.append(Department("Quality & Food Safety",
        "Zero defects reaching the market; full compliance and traceability.", [
        UseCase("QA-01", "Computer-Vision Inline Inspection",
            "Manual visual checks miss label, seal, fill-level and print defects.",
            "Cameras + AI model detect defects at line speed and auto-reject.",
            ["Install cameras at labeller/capper/coder", "Collect and label defect images",
             "Train detection model", "Integrate reject mechanism", "Log every defect with image for traceability"],
            ["Product images", "Defect catalogue", "Batch data"],
            ["Industrial cameras", "Edge device (Jetson)", "MES"],
            ["opencv-python", "ultralytics (YOLO)", "pytorch"],
            ["Defect escape rate", "Customer complaints PPM", "False reject %"],
            "Defect escapes down 80%+.", "High", 12, 5, 3,
            ["Lighting variation", "False rejects"],
            "You are a machine-vision quality engineer.",
            "Specify a vision inspection system for FMCG packs: defect types, camera placement, image dataset plan, model choice, accept/reject logic.",
            "Defect matrix, hardware spec, dataset plan, model pipeline, validation protocol."),
        UseCase("QA-02", "Digital Batch Records & CoA Automation",
            "Paper batch records and manual Certificates of Analysis slow release and audits.",
            "Digital checklists capture QC results; CoA auto-generated and batch released on pass.",
            ["QC results entered on tablet / LIMS", "Rules check specs automatically",
             "Generate CoA PDF", "Auto-release or hold batch in ERP"],
            ["QC specifications", "Test results", "Batch master"],
            ["LIMS", "ERP QM", "Document system"],
            ["pandas", "reportlab / weasyprint", "jinja2"],
            ["Batch release time", "Audit findings"],
            "Release time down 50%; paperless audits.", "Medium", 8, 4, 4,
            ["Regulatory validation of digital records"],
            "You are a QA head in a food/FMCG plant.",
            "Design a digital batch record and CoA automation with spec checks, deviation workflow and audit trail.",
            "Data fields, spec rule table, deviation workflow, CoA template."),
        UseCase("QA-03", "Complaint Analytics & Recall Readiness",
            "Consumer complaints sit in emails; recall traceability takes days.",
            "AI classifies complaints, links to batch, and runs one-click trace forward/back.",
            ["Collect complaints from call centre, email, social, e-com reviews",
             "AI classifies by defect type and severity", "Link to batch via code on pack",
             "Trigger CAPA when threshold crossed", "Mock recall: trace batch to all distributors in minutes"],
            ["Complaints", "Batch genealogy", "Dispatch records"],
            ["CRM", "ERP", "LLM API"],
            ["pandas", "transformers / LLM API", "networkx"],
            ["Complaints per million units", "Traceability time", "CAPA closure"],
            "Traceability from days to under 1 hour.", "Medium", 8, 5, 4,
            ["Missing batch codes on complaints"],
            "You are a consumer-complaint and recall manager.",
            "Create a complaint taxonomy, severity rules, CAPA triggers, and a mock-recall procedure.",
            "Taxonomy table, severity matrix, escalation flow, recall checklist."),
    ]))

    # 5. Warehouse ---------------------------------------------------------- #
    D.append(Department("Inventory & Warehouse",
        "Right stock, right place, FEFO, minimum expiry and damage.", [
        UseCase("WH-01", "Auto Replenishment for Depots",
            "Depot stock transfers planned by phone and Excel; some depots overstocked, others empty.",
            "Min-max / DRP engine auto-creates stock-transfer orders from plants to depots.",
            ["Compute safety stock per SKU-depot from forecast and lead time",
             "Calculate replenishment need daily", "Build full-truck loads",
             "Create STOs in ERP for planner approval"],
            ["Forecast", "Stock on hand", "In-transit", "Lead times", "Truck capacities"],
            ["ERP", "WMS", "Data warehouse"],
            ["pandas", "numpy", "scipy"],
            ["Fill rate", "Days of cover", "Truck utilisation"],
            "Fill rate +5-8 pts; inventory -15%.", "Medium", 8, 5, 4,
            ["Wrong lead times"],
            "You are a distribution requirements planning expert.",
            "Design depot replenishment logic: safety stock formula, reorder point, truck-load building and exception rules.",
            "Formulas, worked example, Python pseudocode, exception list."),
        UseCase("WH-02", "Near-Expiry Stock Alerts & Liquidation",
            "Expired stock write-offs of 1-2% of sales.",
            "Daily FEFO check flags stock nearing expiry and suggests liquidation channel.",
            ["Scan batch-wise stock with expiry", "Flag SKUs < 40% shelf life",
             "Suggest action: transfer, scheme, institutional sale, donation",
             "Track until resolved"],
            ["Batch stock", "Shelf life", "Sales velocity"],
            ["WMS", "ERP", "Email / WhatsApp Business"],
            ["pandas", "smtplib"],
            ["Expiry write-off %", "Near-expiry value"],
            "Write-offs down 30-50%.", "Low", 3, 5, 5,
            ["Distributor stock not visible"],
            "You are an inventory health controller.",
            "Create rules for near-expiry detection and a liquidation decision tree with responsible owners.",
            "Rule table, decision tree, alert message template, weekly report format."),
        UseCase("WH-03", "Warehouse Automation (WMS + Scanning)",
            "Manual picking errors and slow dispatch.",
            "Barcode/RFID scanning, system-directed putaway, pick-path optimisation.",
            ["Barcode every pallet/case", "System-directed putaway by velocity",
             "Wave picking with optimised path", "Scan-to-load verification"],
            ["Item master", "Bin master", "Orders"],
            ["WMS", "Handheld scanners", "RFID"],
            ["OR-Tools (routing)", "pandas"],
            ["Pick accuracy", "Orders per hour", "Dock-to-stock time"],
            "Pick accuracy > 99.8%; productivity +25%.", "High", 16, 4, 3,
            ["Change management on floor"],
            "You are a warehouse operations consultant.",
            "Plan a WMS and scanning rollout for an FMCG depot including slotting logic and pick-path rules.",
            "Process maps, slotting rules, hardware list, rollout phases."),
    ]))

    # 6. Logistics ---------------------------------------------------------- #
    D.append(Department("Logistics & Distribution",
        "Deliver on time and in full at the lowest cost per case.", [
        UseCase("LG-01", "Route & Load Optimisation",
            "Routes planned from experience; trucks half-full.",
            "Daily optimiser builds routes and loads using orders, geo-locations and vehicle capacity.",
            ["Import orders and customer geo-coordinates", "Apply time windows, vehicle types, weight/volume limits",
             "Solve vehicle routing problem", "Push trip sheets to driver app"],
            ["Orders", "Customer locations", "Fleet", "Time windows"],
            ["TMS", "Maps API", "Driver app"],
            ["OR-Tools", "geopy", "folium"],
            ["Cost per case", "Truck utilisation", "OTIF"],
            "Freight cost down 8-15%.", "Medium", 8, 5, 4,
            ["Inaccurate addresses"],
            "You are a logistics optimisation expert.",
            "Build a vehicle routing model with capacity and time windows for FMCG secondary distribution and give Python OR-Tools code.",
            "Model description, Python code, output trip-sheet format, KPIs."),
        UseCase("LG-02", "Freight Invoice Audit",
            "Transporter bills checked manually; overbilling leaks 2-4%.",
            "Bills auto-matched to contracted rates, trips and PODs.",
            ["Read invoices (OCR/e-invoice)", "Match trip, rate card, detention, toll",
             "Auto-approve matches, flag variances", "Post to finance"],
            ["Freight invoices", "Rate cards", "Trip data", "POD"],
            ["OCR / IDP", "ERP", "TMS"],
            ["pdfplumber", "pandas", "rapidfuzz"],
            ["Overbilling recovered", "Invoice processing time"],
            "2-4% freight spend recovered.", "Low", 4, 4, 5,
            ["Rate cards not digitised"],
            "You are a logistics finance auditor.",
            "Design freight bill audit rules and a variance report for transporter invoices.",
            "Matching rules, tolerance table, variance report columns, dispute email template."),
        UseCase("LG-03", "Shipment Tracking & ePOD",
            "Customers call to ask where orders are; POD paper lost, delaying collections.",
            "GPS tracking, ETA alerts and photo-based electronic proof of delivery.",
            ["Track vehicles via GPS/telematics", "Send ETA to customer automatically",
             "Driver captures ePOD photo + signature", "ePOD triggers invoice closure"],
            ["GPS feeds", "Orders", "Customer contacts"],
            ["Telematics", "Driver app", "WhatsApp Business API"],
            ["fastapi", "requests"],
            ["On-time delivery", "POD turnaround", "Where-is-my-order calls"],
            "POD time from 10 days to same day.", "Medium", 6, 4, 4,
            ["Driver adoption"],
            "You are a transport control-tower designer.",
            "Define tracking events, ETA alerts, ePOD flow and exception escalation.",
            "Event list, alert templates, ePOD data fields, escalation matrix."),
    ]))

    # 7. Sales -------------------------------------------------------------- #
    D.append(Department("Sales & Distributor Management",
        "Grow numeric and weighted distribution; drive secondary sales.", [
        UseCase("SL-01", "AI Suggested Order for Retailers",
            "Salesmen take orders from memory; must-sell SKUs missed.",
            "Sales app recommends order per outlet using purchase history, outlet type and focus SKUs.",
            ["Analyse outlet purchase history", "Recommend SKUs and quantities (reorder + cross-sell)",
             "Show in salesman app before visit", "Track acceptance and learn"],
            ["Outlet sales history", "Outlet master", "Focus SKU list", "Schemes"],
            ["DMS / SFA app", "Data warehouse"],
            ["pandas", "implicit / scikit-learn", "fastapi"],
            ["Lines per call", "Strike rate", "Average order value"],
            "Lines per call +15-25%; AOV +8-12%.", "Medium", 10, 5, 4,
            ["Poor outlet data hygiene"],
            "You are a retail sales analytics expert for General Trade.",
            "Design a suggested-order engine: features, recommendation logic, must-sell rules, and how it shows in the salesman app.",
            "Logic description, feature list, Python pseudocode, app screen spec, A/B test plan."),
        UseCase("SL-02", "Distributor Claims Automation",
            "Scheme/damage claims settled in 60-90 days; disputes hurt distributor ROI.",
            "Claims auto-validated against scheme rules and secondary sales; credit notes generated.",
            ["Distributor submits claim in DMS", "System validates against scheme and invoices",
             "Auto-approve within tolerance", "Generate credit note in ERP"],
            ["Scheme master", "Secondary invoices", "Claims"],
            ["DMS", "ERP", "RPA"],
            ["pandas", "pydantic"],
            ["Claim settlement days", "Claim leakage %"],
            "Settlement from 75 to 10 days; leakage down.", "Medium", 8, 5, 4,
            ["Schemes written ambiguously"],
            "You are a sales finance controller.",
            "Create claim validation rules for scheme, damage, display and price-drop claims.",
            "Claim types, validation rules, evidence required, approval matrix."),
        UseCase("SL-03", "Daily Sales Performance Digest",
            "Managers wait for month-end MIS; no daily coaching.",
            "Automated daily WhatsApp/email digest per manager with targets, gaps and AI coaching tips.",
            ["Pull yesterday's sales by territory", "Compare with target and last year",
             "AI writes 5-line digest with top actions", "Send at 8 AM"],
            ["Secondary sales", "Targets", "Beat plans"],
            ["DMS", "WhatsApp Business API / email", "LLM API"],
            ["pandas", "jinja2", "requests"],
            ["Target achievement", "Beat adherence"],
            "Faster corrective action; 2-4% sales uplift.", "Low", 3, 4, 5,
            ["Message fatigue"],
            "You are a regional sales manager coach.",
            "Write the daily digest template: KPIs to show, exception rules, and AI coaching tips logic.",
            "Message template with placeholders, exception rules, 10 example coaching tips."),
        UseCase("SL-04", "Retail Execution with Image Recognition",
            "Shelf share, planogram and visibility checked manually and unreliably.",
            "Salesman photographs shelf; AI counts facings, checks planogram, price and out-of-stock.",
            ["Salesman snaps shelf photo", "Image recognition identifies SKUs and competitors",
             "Compute share of shelf and OSA", "Score outlet and trigger incentive"],
            ["Shelf images", "Planograms", "SKU image library"],
            ["SFA app", "IR vendor or custom model"],
            ["ultralytics (YOLO)", "opencv-python"],
            ["Share of shelf", "On-shelf availability", "Planogram compliance"],
            "Visibility spend ROI measurable; OSA +5 pts.", "High", 14, 4, 3,
            ["Image quality", "Model upkeep for new packs"],
            "You are a retail execution (perfect store) lead.",
            "Define a perfect-store scorecard using image recognition: KPIs, weights, thresholds and incentive link.",
            "Scorecard, KPI definitions, photo guidelines, incentive slabs."),
    ]))

    # 8. Trade & Marketing ------------------------------------------------- #
    D.append(Department("Marketing & Trade Promotions",
        "Spend marketing and trade money where it earns the best return.", [
        UseCase("MK-01", "Trade Promotion Optimisation (TPO)",
            "10-20% of revenue spent on trade promotions with little ROI evidence.",
            "Post-event analysis + uplift models predict and rank promotions by ROI.",
            ["Tag every promotion with mechanics and cost", "Measure baseline vs. uplift",
             "Model cannibalisation and post-promo dip", "Simulate future promotions before approval"],
            ["Promotion calendar", "Sales", "Trade spend", "Pricing"],
            ["TPM tool", "Data warehouse"],
            ["pandas", "statsmodels", "lightgbm"],
            ["Promotion ROI", "Incremental volume", "Trade spend % of sales"],
            "Trade spend efficiency +10-20%.", "High", 14, 5, 3,
            ["Baseline hard to estimate"],
            "You are a revenue growth management (RGM) analyst.",
            "Build a promotion post-evaluation and simulation method: baseline, uplift, cannibalisation, ROI formula.",
            "Methodology, formulas, Python approach, promotion ranking table template."),
        UseCase("MK-02", "AI Content Factory",
            "Agencies take weeks for product copy, social posts and e-com listings.",
            "LLM generates on-brand copy, translations and listing content with human review.",
            ["Load brand guidelines and claims allowed", "Generate copy variants per channel/language",
             "Compliance check for claims", "Human approval then publish"],
            ["Brand guidelines", "Product specs", "Approved claims"],
            ["LLM API", "DAM", "Social scheduler"],
            ["anthropic / LLM SDK", "jinja2"],
            ["Content turnaround", "Engagement rate", "Agency cost"],
            "Content time from weeks to days; cost -40%.", "Low", 4, 4, 5,
            ["Unapproved health claims", "Brand tone drift"],
            "You are a brand copywriter for FMCG products.",
            "Create product listing content and 5 social posts per SKU within brand voice and approved claims only.",
            "Title, bullets, description, keywords, 5 social posts, list of claims used."),
        UseCase("MK-03", "Social Listening & Consumer Insights",
            "Consumer sentiment checked only through yearly surveys.",
            "Continuous analysis of reviews and social mentions for sentiment, themes and competitor moves.",
            ["Collect reviews from e-com and social (via approved APIs)", "Classify sentiment and themes",
             "Detect spikes", "Weekly insight report"],
            ["Reviews", "Social mentions", "Ratings"],
            ["Social listening tool", "LLM API"],
            ["pandas", "transformers", "bertopic"],
            ["Net sentiment", "Rating trend", "Share of voice"],
            "Faster product fixes and campaign insight.", "Medium", 6, 4, 4,
            ["Platform terms of use"],
            "You are a consumer insights manager.",
            "Analyse consumer reviews: extract themes, sentiment by attribute (taste, pack, price) and actions.",
            "Theme table with sentiment, top 5 issues, top 5 praises, recommended actions."),
    ]))

    # 9. E-commerce --------------------------------------------------------- #
    D.append(Department("E-commerce & Modern Trade",
        "Win online and in key accounts with availability, content and price.", [
        UseCase("EC-01", "Digital Shelf Monitoring",
            "Out-of-stock, wrong price and poor search rank on marketplaces go unnoticed.",
            "Daily tracking of availability, price, rank, ratings and content across platforms.",
            ["Collect data via platform APIs / approved providers", "Compare to target price and content",
             "Alert key account manager on gaps", "Weekly digital-shelf scorecard"],
            ["Marketplace data", "Target price list", "Content master"],
            ["Digital-shelf tool", "Data warehouse"],
            ["pandas", "requests"],
            ["Online availability", "Search rank", "Price compliance"],
            "Online sales +5-10%.", "Medium", 6, 4, 4,
            ["Platform terms of use"],
            "You are an e-commerce key account manager.",
            "Define digital shelf KPIs, alert rules and weekly scorecard for marketplaces and quick commerce.",
            "KPI list, alert thresholds, scorecard layout, action playbook."),
        UseCase("EC-02", "PO & Invoice Automation for Modern Trade",
            "Key account POs arrive as PDFs/emails and are keyed manually.",
            "PO extraction, auto sales order creation, ASN and e-invoice generation.",
            ["Read PO from email/portal", "Extract lines with IDP", "Validate price/SKU mapping",
             "Create sales order in ERP", "Send ASN and invoice"],
            ["POs", "Customer SKU mapping", "Price agreements"],
            ["IDP/OCR", "ERP", "EDI"],
            ["pdfplumber", "pandas", "rapidfuzz"],
            ["Order processing time", "Order errors", "Fill rate"],
            "Order entry time down 80%.", "Low", 5, 4, 5,
            ["PO format changes"],
            "You are an order-to-cash automation specialist.",
            "Design an automated PO-to-invoice flow for modern trade customers with validations and exception handling.",
            "Flow steps, validation rules, exception queue design, KPI list."),
    ]))

    # 10. Customer service -------------------------------------------------- #
    D.append(Department("Customer & Consumer Service",
        "Fast, consistent answers to distributors, retailers and consumers.", [
        UseCase("CS-01", "AI Chatbot for Distributors & Retailers",
            "Sales office flooded with calls on order status, schemes, ledger balance.",
            "WhatsApp/Web bot answers from live ERP/DMS data; hands over to humans when needed.",
            ["Connect bot to order, ledger and scheme APIs", "Authenticate user by registered number",
             "Answer FAQs and data queries", "Escalate complex issues with full context"],
            ["Orders", "Ledgers", "Schemes", "FAQs"],
            ["WhatsApp Business API", "LLM API", "CRM"],
            ["fastapi", "anthropic / LLM SDK", "redis"],
            ["Self-service rate", "Response time", "CSAT"],
            "60% of queries self-served.", "Medium", 8, 4, 4,
            ["Wrong answers if data stale", "Data privacy"],
            "You are a customer-service bot designer for FMCG distributors.",
            "Design intents, answer sources, guardrails and escalation rules for a distributor/retailer chatbot.",
            "Intent list, data source per intent, sample conversations, guardrails, escalation rules."),
    ]))

    # 11. Finance ----------------------------------------------------------- #
    D.append(Department("Finance & Accounts",
        "Faster close, accurate margins, tight cash control.", [
        UseCase("FN-01", "Accounts Payable Invoice Automation",
            "Thousands of vendor invoices keyed manually; late-payment penalties.",
            "OCR/e-invoice ingestion, 3-way match (PO-GRN-Invoice), auto-posting.",
            ["Capture invoice from email/portal", "Extract fields", "3-way match",
             "Auto-post if match, route exceptions", "Schedule payment by terms"],
            ["Invoices", "POs", "GRNs", "Vendor master"],
            ["IDP/OCR", "ERP FI", "RPA"],
            ["pdfplumber", "pandas"],
            ["Cost per invoice", "% touchless", "Early-payment discount captured"],
            "70-80% touchless; cost per invoice -60%.", "Medium", 8, 5, 4,
            ["Poor-quality scans"],
            "You are an AP automation lead.",
            "Design 3-way match rules, tolerances, exception categories and approval workflow.",
            "Match rules, tolerance table, exception codes, workflow diagram in text."),
        UseCase("FN-02", "Collections & Credit Risk",
            "Distributor overdues rise; credit limits not reviewed.",
            "Credit scoring + automated reminders + order block rules.",
            ["Score distributors on payment behaviour and sales", "Send reminders before/after due date",
             "Suggest credit limit changes", "Auto-hold orders beyond rule (with override)"],
            ["AR ledger", "Payment history", "Sales trend"],
            ["ERP", "WhatsApp/email", "Payment gateway"],
            ["pandas", "scikit-learn"],
            ["DSO", "Overdue %", "Bad debt"],
            "DSO down 5-10 days.", "Low", 5, 5, 4,
            ["Relationship sensitivity"],
            "You are a credit control manager.",
            "Create a distributor credit scoring model and collections cadence with message templates.",
            "Score factors and weights, risk bands, actions per band, reminder templates."),
        UseCase("FN-03", "Automated Month-End Close & Margin Analytics",
            "Close takes 8-10 days; SKU profitability unknown.",
            "Automated reconciliations, accruals, and SKU/customer P&L.",
            ["Auto bank & intercompany reconciliation", "Accrual calculations from rules",
             "Allocate costs to SKU/channel", "Publish SKU-customer P&L"],
            ["GL", "Bank statements", "Cost centres", "Sales"],
            ["ERP", "Data warehouse", "Power BI"],
            ["pandas", "rapidfuzz"],
            ["Days to close", "Reconciliation breaks", "SKU margin visibility"],
            "Close from 10 to 4 days.", "Medium", 10, 4, 3,
            ["Allocation logic disputes"],
            "You are an FP&A and controllership expert.",
            "Design a fast-close checklist and SKU x customer profitability model.",
            "Close calendar, automation list, allocation drivers, P&L layout."),
    ]))

    # 12. HR ---------------------------------------------------------------- #
    D.append(Department("Human Resources",
        "Hire fast, pay right, keep frontline sales and plant teams engaged.", [
        UseCase("HR-01", "Frontline Hiring Automation",
            "High attrition in salesmen and plant workers; slow hiring.",
            "Automated job posting, CV screening, WhatsApp interview scheduling and onboarding.",
            ["Post jobs to boards", "Screen CVs against criteria (with human review)",
             "Schedule interviews automatically", "Digital onboarding documents"],
            ["Job descriptions", "Applications"],
            ["ATS", "WhatsApp Business API", "LLM API"],
            ["pandas", "LLM SDK"],
            ["Time to hire", "Cost per hire", "90-day attrition"],
            "Time to hire down 40%.", "Low", 5, 3, 5,
            ["Bias in screening - keep humans in decision"],
            "You are a talent acquisition lead.",
            "Create fair screening criteria and interview questions for FMCG sales representatives.",
            "Criteria table, 10 interview questions, scoring rubric, bias safeguards."),
        UseCase("HR-02", "Sales Incentive Calculation",
            "Incentives computed in Excel; disputes and delays every month.",
            "Rule engine computes incentives from DMS data with transparent statements.",
            ["Encode incentive scheme rules", "Pull achievement data", "Compute payout",
             "Publish statements to app", "Send to payroll"],
            ["Targets", "Achievement", "Scheme rules"],
            ["DMS", "HRMS / Payroll"],
            ["pandas", "pydantic"],
            ["Payout time", "Disputes"],
            "Payout on day 3 instead of day 20.", "Low", 4, 4, 5,
            ["Scheme complexity"],
            "You are a sales compensation analyst.",
            "Convert this incentive scheme into precise rules and a calculation example.",
            "Rule table, formula, worked example, statement layout."),
    ]))

    # 13. Compliance -------------------------------------------------------- #
    D.append(Department("Regulatory, Compliance & Sustainability",
        "Stay compliant on tax, labelling, EPR and ESG with less effort.", [
        UseCase("RC-01", "Label & Artwork Compliance Check",
            "Artwork errors (FSSAI/legal metrology/allergen) cause recalls and fines.",
            "AI checks artwork text against regulations and master data before approval.",
            ["Extract text from artwork PDF", "Compare with spec: ingredients, nutrition, MRP, allergens",
             "Check mandatory declarations", "Report gaps to regulatory team"],
            ["Artwork files", "Product specs", "Regulatory checklist"],
            ["Artwork management", "LLM API"],
            ["pdfplumber", "pytesseract", "LLM SDK"],
            ["Artwork errors", "Approval cycle time"],
            "Artwork errors down 90%.", "Low", 5, 5, 4,
            ["Regulation changes - keep checklist updated"],
            "You are a food regulatory affairs specialist.",
            "Check this label text against the mandatory labelling checklist and the product spec; list every gap.",
            "Checklist table (item, required, found, pass/fail), gap list, suggested corrections."),
        UseCase("RC-02", "Tax & Statutory Filing Automation",
            "GST/e-way bill/TDS reconciliation is manual and error-prone.",
            "Automated reconciliation of returns vs. books with vendor follow-ups.",
            ["Download returns data", "Reconcile with purchase register", "Flag mismatches",
             "Email vendors for correction"],
            ["Tax portal data", "Purchase register"],
            ["GST suvidha provider", "ERP"],
            ["pandas", "rapidfuzz"],
            ["Input credit lost", "Filing timeliness"],
            "Recover 0.5-1% of input credit.", "Low", 4, 4, 5,
            ["Law changes"],
            "You are an indirect tax manager.",
            "Design reconciliation logic between tax-portal data and purchase register.",
            "Matching keys, mismatch categories, vendor email template, monthly report."),
        UseCase("RC-03", "EPR & ESG Data Automation",
            "Plastic EPR, energy, water and emissions data collected by email from sites.",
            "Sensors and forms feed an ESG data hub with automatic reports.",
            ["Collect plastic packaging sold by SKU", "Capture energy/water meters",
             "Compute emissions (Scope 1, 2)", "Generate EPR and ESG reports"],
            ["Packaging BOM", "Sales", "Meter readings", "Fuel bills"],
            ["ESG platform", "IoT meters"],
            ["pandas"],
            ["Plastic EPR compliance", "Energy per tonne", "CO2e per tonne"],
            "Audit-ready ESG data.", "Medium", 8, 3, 4,
            ["Data gaps at sites"],
            "You are an ESG reporting manager.",
            "Define the ESG and EPR data model, calculation methods and report outline.",
            "Data fields, formulas, report outline, data owner list."),
    ]))

    # 14. IT / Data --------------------------------------------------------- #
    D.append(Department("IT, Data & AI Platform",
        "Provide the data foundation, integration and governance for all automations.", [
        UseCase("IT-01", "Unified Data Platform",
            "Data scattered in ERP, DMS, Excel and vendor tools; no single truth.",
            "Cloud data warehouse with automated pipelines and a shared KPI layer.",
            ["Connect sources (ERP, DMS, SFA, TMS, WMS, e-com)", "Nightly/real-time ingestion",
             "Clean, model (dimensions/facts)", "Define standard KPI definitions", "Access controls"],
            ["All source systems"],
            ["Snowflake / BigQuery / Postgres", "Airflow / dbt", "Power BI"],
            ["sqlalchemy", "dbt", "airflow", "great_expectations"],
            ["Data freshness", "Data quality score", "Report adoption"],
            "Foundation for every use case.", "High", 16, 5, 3,
            ["Master data quality"],
            "You are an FMCG data architect.",
            "Design the target data platform: sources, layers, core data model (sales, stock, outlet, SKU), and governance.",
            "Architecture layers, entity list, pipeline schedule, governance roles."),
        UseCase("IT-02", "Master Data Governance",
            "Duplicate outlets, wrong SKU attributes, inconsistent hierarchies.",
            "Automated data quality rules, duplicate detection and approval workflow for new masters.",
            ["Define mandatory fields and rules", "Detect duplicates with fuzzy matching",
             "Workflow for creation/changes", "Data quality dashboard"],
            ["Customer, SKU, vendor masters"],
            ["MDG tool / custom", "Data warehouse"],
            ["rapidfuzz", "pandas", "great_expectations"],
            ["Duplicate %", "Completeness %", "Master creation time"],
            "Data quality > 98%.", "Medium", 8, 4, 4,
            ["Ownership unclear"],
            "You are a master data governance lead.",
            "Write data quality rules and duplicate-detection logic for outlet and SKU masters.",
            "Rule list, matching logic, workflow, DQ dashboard metrics."),
    ]))

    return D


# --------------------------------------------------------------------------- #
# Cross-cutting sections
# --------------------------------------------------------------------------- #
ROADMAP = [
    ("Phase 0 - Foundation (Month 0-2)",
     ["Set up Automation CoE (owner, analysts, IT)", "Inventory processes and pain points",
      "Stand up data platform & master data clean-up", "Define KPI baselines"]),
    ("Phase 1 - Quick Wins (Month 2-5)",
     ["Near-expiry alerts", "Daily sales digest", "Freight invoice audit", "Supplier scorecard",
      "Label compliance check", "PO-to-invoice for modern trade", "Sales incentive engine"]),
    ("Phase 2 - Core Operations (Month 5-12)",
     ["AI demand forecasting", "Depot auto-replenishment", "Route optimisation", "Distributor claims",
      "AP automation", "Suggested order", "Real-time OEE"]),
    ("Phase 3 - Advanced AI (Month 12-24)",
     ["Predictive maintenance", "Vision inspection", "Trade promotion optimisation",
      "Image-recognition retail execution", "Production scheduling optimiser", "Distributor chatbot"]),
]

ARCHITECTURE = """\
 [Sources]  ERP | DMS | SFA | WMS | TMS | MES/PLC | E-com | CRM | External (weather, commodities)
     |
     v
 [Integration]  APIs / OPC-UA / MQTT / SFTP  -->  Airflow orchestration  -->  data-quality checks
     |
     v
 [Data Platform]  Raw -> Clean -> Business layer (Sales, Stock, Outlet, SKU, Supplier, Asset)
     |
     +--> [Analytics & BI]   Power BI / Tableau dashboards, KPI layer
     +--> [ML Services]      Forecasting, optimisation, vision, anomaly detection (Python, FastAPI)
     +--> [GenAI Layer]      LLM API + prompt library + retrieval over policies/SOPs
     +--> [Workflow / RPA]   Approvals, ERP postings, notifications (email / Teams / WhatsApp)
     |
     v
 [People]  Planners, buyers, plant, sales, finance  --> human approval on key decisions
"""

GOVERNANCE = [
    "Automation Centre of Excellence: business owner + process lead + data engineer + ML engineer + RPA developer.",
    "Every automation has a named business owner and a KPI baseline before build.",
    "Human-in-the-loop for money movement, pricing, credit holds, hiring decisions and customer messages.",
    "Data privacy: consent for consumer/retailer data, role-based access, no personal data in prompts unless required.",
    "Model monitoring: accuracy drift alerts, monthly review, retraining schedule.",
    "Change management: train users, show 'why' behind recommendations, capture overrides.",
    "Security: secrets in a vault, least-privilege service accounts, audit logs on all bots.",
]

MASTER_PROMPTS = {
    "Automation discovery workshop":
        "You are an FMCG digital transformation consultant. For {name} ({context}), run an automation "
        "discovery: list the top 30 repetitive processes across all departments, estimate hours spent per "
        "month, error rate, and automation potential (RPA / AI / optimisation / IoT). Output a ranked table "
        "with value, feasibility, and suggested tool.",
    "Business case / ROI":
        "You are an FMCG CFO advisor. Build a 3-year business case for the automation programme at {name} "
        "({context}). Include investment (software, hardware, people), savings by use case, payback, NPV at "
        "12%, risks and sensitivity. State every assumption.",
    "Board presentation":
        "You are a strategy consultant. Write a 10-slide board presentation outline for {name} explaining the "
        "automation vision, roadmap, investment, expected KPIs and governance. One headline and 3 bullets per slide.",
    "Process documentation (SOP)":
        "You are a process excellence lead. Write an SOP for the automated process '<PROCESS NAME>' at {name}: "
        "purpose, scope, roles (RACI), step-by-step flow, system steps vs. human steps, exceptions, controls, KPIs.",
    "Vendor / tool selection":
        "You are an IT procurement advisor. Create an RFP evaluation matrix for selecting a <TOOL TYPE> for "
        "{name} ({context}): functional, technical, commercial and support criteria with weights.",
    "Change management":
        "You are an organisational change expert. Create a change management and training plan for field "
        "sales and plant teams at {name} adopting new automation tools; include communication calendar, "
        "champions network and adoption KPIs.",
}


# --------------------------------------------------------------------------- #
# Writers
# --------------------------------------------------------------------------- #
def bullet(items: list[str]) -> str:
    return "\n".join(f"- {i}" for i in items)


def numbered(items: list[str]) -> str:
    return "\n".join(f"{n}. {i}" for n, i in enumerate(items, 1))


def write_markdown(depts: list[Department], co: CompanyProfile, path: Path) -> None:
    all_uc = [u for d in depts for u in d.use_cases]
    out: list[str] = []
    out.append(f"# Automation Blueprint - {co.name}\n")
    out.append(f"_Generated {date.today().isoformat()} by fmcg_automation.py_\n")
    out.append("## 1. Company Profile\n")
    out.append(bullet(co.context().split(" | ")) + "\n")

    out.append("## 2. Executive Summary\n")
    p1 = sum(u.priority.startswith("P1") for u in all_uc)
    p2 = sum(u.priority.startswith("P2") for u in all_uc)
    out.append(
        f"{len(all_uc)} automation use cases across {len(depts)} departments. "
        f"{p1} are quick wins (P1), {p2} are strategic (P2). Start with the data platform and quick wins "
        "to prove value in 90 days, then scale into forecasting, replenishment, logistics and AI-driven "
        "sales and manufacturing.\n")

    out.append("## 3. Prioritised Backlog\n")
    out.append("| ID | Use case | Department | Value | Feasibility | Score | Priority | Effort | Weeks |")
    out.append("|---|---|---|---|---|---|---|---|---|")
    ranked = sorted(((d, u) for d in depts for u in d.use_cases), key=lambda x: -x[1].priority_score)
    for d, u in ranked:
        out.append(f"| {u.id} | {u.title} | {d.name} | {u.value} | {u.feasibility} | "
                   f"{u.priority_score} | {u.priority} | {u.effort} | {u.timeline_weeks} |")
    out.append("")

    out.append("## 4. Target Architecture\n")
    out.append("```text\n" + ARCHITECTURE + "```\n")

    out.append("## 5. Department-by-Department Detail\n")
    for i, d in enumerate(depts, 1):
        out.append(f"### 5.{i} {d.name}\n")
        out.append(f"**Objective:** {d.objective}\n")
        for u in d.use_cases:
            out.append(f"#### {u.id} - {u.title}\n")
            out.append(f"**Priority:** {u.priority} (score {u.priority_score}) | "
                       f"**Effort:** {u.effort} | **Timeline:** ~{u.timeline_weeks} weeks\n")
            out.append(f"**Problem today:** {u.problem}\n")
            out.append(f"**Automation idea:** {u.solution}\n")
            out.append("**How it works:**\n\n" + numbered(u.workflow) + "\n")
            out.append("**Data needed:**\n\n" + bullet(u.data_inputs) + "\n")
            out.append(f"**Systems / tools:** {', '.join(u.tools)}  \n"
                       f"**Python stack:** {', '.join(u.python_stack)}\n")
            out.append("**KPIs to track:**\n\n" + bullet(u.kpis) + "\n")
            out.append(f"**Expected impact:** {u.impact}\n")
            out.append("**Risks & mitigation:**\n\n" + bullet(u.risks) + "\n")
            out.append("**Ready-to-use AI prompt:**\n\n```text\n" + u.build_prompt(co) + "\n```\n")

    out.append("## 6. Implementation Roadmap\n")
    for phase, items in ROADMAP:
        out.append(f"**{phase}**\n\n" + bullet(items) + "\n")

    out.append("## 7. Governance & Controls\n")
    out.append(bullet(GOVERNANCE) + "\n")

    out.append("## 8. Programme-Level Master Prompts\n")
    for title, tpl in MASTER_PROMPTS.items():
        out.append(f"**{title}**\n\n```text\n{tpl.format(name=co.name, context=co.context())}\n```\n")

    path.write_text("\n".join(out), encoding="utf-8")


def write_json(depts: list[Department], co: CompanyProfile, path: Path) -> None:
    payload = {
        "company": asdict(co),
        "generated": date.today().isoformat(),
        "use_case_prompts": [
            {"id": u.id, "department": d.name, "title": u.title, "priority": u.priority,
             "prompt": u.build_prompt(co)}
            for d in depts for u in d.use_cases
        ],
        "master_prompts": {k: v.format(name=co.name, context=co.context())
                           for k, v in MASTER_PROMPTS.items()},
    }
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def write_csv(depts: list[Department], path: Path) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Department", "Use case", "Problem", "Automation idea", "Data inputs",
                    "Tools", "Python stack", "KPIs", "Expected impact", "Effort", "Weeks",
                    "Value", "Feasibility", "Score", "Priority", "Risks"])
        for d in depts:
            for u in d.use_cases:
                w.writerow([u.id, d.name, u.title, u.problem, u.solution, "; ".join(u.data_inputs),
                            "; ".join(u.tools), "; ".join(u.python_stack), "; ".join(u.kpis),
                            u.impact, u.effort, u.timeline_weeks, u.value, u.feasibility,
                            u.priority_score, u.priority, "; ".join(u.risks)])


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def main() -> None:
    ap = argparse.ArgumentParser(description="Generate an FMCG automation blueprint and AI prompts.")
    defaults = CompanyProfile()
    ap.add_argument("--company", default=defaults.name)
    ap.add_argument("--region", default=defaults.region)
    ap.add_argument("--categories", default=defaults.categories)
    ap.add_argument("--revenue", default=defaults.revenue)
    ap.add_argument("--erp", default=defaults.erp)
    ap.add_argument("--distributors", type=int, default=defaults.distributors)
    ap.add_argument("--outlets", type=int, default=defaults.outlets)
    ap.add_argument("--plants", type=int, default=defaults.plants)
    ap.add_argument("--warehouses", type=int, default=defaults.warehouses)
    ap.add_argument("--skus", type=int, default=defaults.skus)
    ap.add_argument("--department", help="Only include departments whose name contains this text")
    ap.add_argument("--list", action="store_true", help="List departments and use cases, then exit")
    ap.add_argument("--out", default=".", help="Output folder")
    a = ap.parse_args()

    co = CompanyProfile(a.company, a.region, a.categories, a.revenue, a.erp, a.distributors,
                        a.outlets, a.plants, a.warehouses, a.skus)
    depts = build_departments()

    if a.list:
        for d in depts:
            print(d.name)
            for u in d.use_cases:
                print(f"   {u.id}  {u.title}  [{u.priority}]")
        return

    if a.department:
        depts = [d for d in depts if a.department.lower() in d.name.lower()]
        if not depts:
            raise SystemExit(f"No department matches '{a.department}'. Use --list to see names.")

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    write_markdown(depts, co, out / "FMCG_Automation_Blueprint.md")
    write_json(depts, co, out / "fmcg_prompts.json")
    write_csv(depts, out / "fmcg_automation_backlog.csv")

    n = sum(len(d.use_cases) for d in depts)
    print(f"Generated blueprint for {co.name}: {len(depts)} departments, {n} use cases.")
    print(f"  {out / 'FMCG_Automation_Blueprint.md'}")
    print(f"  {out / 'fmcg_prompts.json'}")
    print(f"  {out / 'fmcg_automation_backlog.csv'}")


if __name__ == "__main__":
    main()
