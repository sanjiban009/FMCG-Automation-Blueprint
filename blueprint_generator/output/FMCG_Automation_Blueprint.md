# Automation Blueprint - Acme Consumer Products

_Generated 2026-12-17 by fmcg_automation.py_

## 1. Company Profile

- Company: Acme Consumer Products
- Region: India
- Categories: packaged foods, beverages, personal care, home care
- Annual revenue: INR 500 Cr
- ERP: SAP S/4HANA
- Plants: 3
- Warehouses: 12
- Active SKUs: 650
- Distributors: 300
- Retail outlets: 80000
- Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa

## 2. Executive Summary

37 automation use cases across 14 departments. 24 are quick wins (P1), 12 are strategic (P2). Start with the data platform and quick wins to prove value in 90 days, then scale into forecasting, replenishment, logistics and AI-driven sales and manufacturing.

## 3. Prioritised Backlog

| ID | Use case | Department | Value | Feasibility | Score | Priority | Effort | Weeks |
|---|---|---|---|---|---|---|---|---|
| WH-02 | Near-Expiry Stock Alerts & Liquidation | Inventory & Warehouse | 5 | 5 | 25 | P1 - Quick win | Low | 3 |
| PR-03 | Supplier Risk & Performance Scorecard | Procurement & Sourcing | 4 | 5 | 20 | P1 - Quick win | Low | 4 |
| QA-03 | Complaint Analytics & Recall Readiness | Quality & Food Safety | 5 | 4 | 20 | P1 - Quick win | Medium | 8 |
| WH-01 | Auto Replenishment for Depots | Inventory & Warehouse | 5 | 4 | 20 | P1 - Quick win | Medium | 8 |
| LG-01 | Route & Load Optimisation | Logistics & Distribution | 5 | 4 | 20 | P1 - Quick win | Medium | 8 |
| LG-02 | Freight Invoice Audit | Logistics & Distribution | 4 | 5 | 20 | P1 - Quick win | Low | 4 |
| SL-01 | AI Suggested Order for Retailers | Sales & Distributor Management | 5 | 4 | 20 | P1 - Quick win | Medium | 10 |
| SL-02 | Distributor Claims Automation | Sales & Distributor Management | 5 | 4 | 20 | P1 - Quick win | Medium | 8 |
| SL-03 | Daily Sales Performance Digest | Sales & Distributor Management | 4 | 5 | 20 | P1 - Quick win | Low | 3 |
| MK-02 | AI Content Factory | Marketing & Trade Promotions | 4 | 5 | 20 | P1 - Quick win | Low | 4 |
| EC-02 | PO & Invoice Automation for Modern Trade | E-commerce & Modern Trade | 4 | 5 | 20 | P1 - Quick win | Low | 5 |
| FN-01 | Accounts Payable Invoice Automation | Finance & Accounts | 5 | 4 | 20 | P1 - Quick win | Medium | 8 |
| FN-02 | Collections & Credit Risk | Finance & Accounts | 5 | 4 | 20 | P1 - Quick win | Low | 5 |
| HR-02 | Sales Incentive Calculation | Human Resources | 4 | 5 | 20 | P1 - Quick win | Low | 4 |
| RC-01 | Label & Artwork Compliance Check | Regulatory, Compliance & Sustainability | 5 | 4 | 20 | P1 - Quick win | Low | 5 |
| RC-02 | Tax & Statutory Filing Automation | Regulatory, Compliance & Sustainability | 4 | 5 | 20 | P1 - Quick win | Low | 4 |
| DP-02 | Automated S&OP Pack | Demand Planning & Forecasting | 4 | 4 | 16 | P1 - Quick win | Medium | 6 |
| PR-01 | Automated Purchase Requisition to PO | Procurement & Sourcing | 4 | 4 | 16 | P1 - Quick win | Medium | 8 |
| QA-02 | Digital Batch Records & CoA Automation | Quality & Food Safety | 4 | 4 | 16 | P1 - Quick win | Medium | 8 |
| LG-03 | Shipment Tracking & ePOD | Logistics & Distribution | 4 | 4 | 16 | P1 - Quick win | Medium | 6 |
| MK-03 | Social Listening & Consumer Insights | Marketing & Trade Promotions | 4 | 4 | 16 | P1 - Quick win | Medium | 6 |
| EC-01 | Digital Shelf Monitoring | E-commerce & Modern Trade | 4 | 4 | 16 | P1 - Quick win | Medium | 6 |
| CS-01 | AI Chatbot for Distributors & Retailers | Customer & Consumer Service | 4 | 4 | 16 | P1 - Quick win | Medium | 8 |
| IT-02 | Master Data Governance | IT, Data & AI Platform | 4 | 4 | 16 | P1 - Quick win | Medium | 8 |
| DP-01 | AI Demand Forecasting (SKU x Depot x Week) | Demand Planning & Forecasting | 5 | 3 | 15 | P2 - Strategic | High | 16 |
| MF-01 | Real-time OEE Monitoring | Manufacturing & Production | 5 | 3 | 15 | P2 - Strategic | High | 14 |
| QA-01 | Computer-Vision Inline Inspection | Quality & Food Safety | 5 | 3 | 15 | P2 - Strategic | High | 12 |
| MK-01 | Trade Promotion Optimisation (TPO) | Marketing & Trade Promotions | 5 | 3 | 15 | P2 - Strategic | High | 14 |
| HR-01 | Frontline Hiring Automation | Human Resources | 3 | 5 | 15 | P2 - Strategic | Low | 5 |
| IT-01 | Unified Data Platform | IT, Data & AI Platform | 5 | 3 | 15 | P2 - Strategic | High | 16 |
| PR-02 | Commodity Price Intelligence | Procurement & Sourcing | 4 | 3 | 12 | P2 - Strategic | Medium | 6 |
| MF-03 | Automated Production Scheduling | Manufacturing & Production | 4 | 3 | 12 | P2 - Strategic | High | 12 |
| WH-03 | Warehouse Automation (WMS + Scanning) | Inventory & Warehouse | 4 | 3 | 12 | P2 - Strategic | High | 16 |
| SL-04 | Retail Execution with Image Recognition | Sales & Distributor Management | 4 | 3 | 12 | P2 - Strategic | High | 14 |
| FN-03 | Automated Month-End Close & Margin Analytics | Finance & Accounts | 4 | 3 | 12 | P2 - Strategic | Medium | 10 |
| RC-03 | EPR & ESG Data Automation | Regulatory, Compliance & Sustainability | 3 | 4 | 12 | P2 - Strategic | Medium | 8 |
| MF-02 | Predictive Maintenance | Manufacturing & Production | 4 | 2 | 8 | P3 - Later | High | 16 |

## 4. Target Architecture

```text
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
```

## 5. Department-by-Department Detail

### 5.1 Demand Planning & Forecasting

**Objective:** Predict demand by SKU x location x week to cut stock-outs and excess stock.

#### DP-01 - AI Demand Forecasting (SKU x Depot x Week)

**Priority:** P2 - Strategic (score 15) | **Effort:** High | **Timeline:** ~16 weeks

**Problem today:** Forecasts built in Excel from last year's sales; 35-50% error; frequent stock-outs and expiries.

**Automation idea:** Machine-learning forecast that blends sales history, promotions, seasonality, festivals, weather and price changes.

**How it works:**

1. Extract 3 years of secondary + primary sales from ERP/DMS nightly
2. Clean data: fill gaps, remove stock-out-suppressed demand, tag promotions
3. Add external signals: festival calendar, weather, price changes, competitor activity
4. Train models per SKU cluster (LightGBM / Prophet) and back-test
5. Publish weekly forecast to planners' dashboard with confidence bands
6. Planner overrides captured with reason codes; model learns from overrides
7. Push approved forecast to ERP as the demand plan

**Data needed:**

- Primary & secondary sales
- Promotion calendar
- Price list history
- Festival/holiday calendar
- Weather data
- Stock-out logs

**Systems / tools:** ERP / DMS, Data warehouse (BigQuery/Snowflake/Postgres), Power BI / Tableau, Airflow  
**Python stack:** pandas, lightgbm, prophet / statsforecast, scikit-learn, sqlalchemy, airflow

**KPIs to track:**

- Forecast accuracy (1 - WMAPE)
- Forecast bias
- Stock-out %
- Days of inventory

**Expected impact:** Forecast error down 20-35%; inventory down 10-20%; stock-outs down 30%.

**Risks & mitigation:**

- Poor data quality
- Planner distrust of 'black box'
- New-launch SKUs with no history

**Ready-to-use AI prompt:**

```text
ROLE: You are a senior FMCG demand-planning data scientist.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Forecasts built in Excel from last year's sales; 35-50% error; frequent stock-outs and expiries.

TASK: Design an end-to-end demand forecasting automation: data pipeline, feature list, model choice per SKU segment (fast/slow/new/seasonal), back-testing approach, override workflow and Python code skeleton for training and weekly scoring.

INPUT DATA AVAILABLE: Primary & secondary sales, Promotion calendar, Price list history, Festival/holiday calendar, Weather data, Stock-out logs.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: 1) Architecture summary 2) Feature table 3) Model strategy by SKU segment 4) Python code skeleton 5) KPI dashboard spec 6) 16-week rollout plan.
```

#### DP-02 - Automated S&OP Pack

**Priority:** P1 - Quick win (score 16) | **Effort:** Medium | **Timeline:** ~6 weeks

**Problem today:** Monthly S&OP deck takes analysts 5-6 days of copy-paste from 8 reports.

**Automation idea:** Script assembles demand, supply, inventory and financial gap analysis into a standard S&OP pack automatically.

**How it works:**

1. Pull forecast, capacity, inventory and budget data on day 1 of the month
2. Compute demand-vs-supply gaps and revenue-at-risk by brand
3. Generate charts and an AI-written executive summary
4. Email the pack and create action items in the tracker

**Data needed:**

- Demand plan
- Production capacity
- Inventory
- Budget / AOP

**Systems / tools:** Data warehouse, Power BI, Email / Teams, LLM API  
**Python stack:** pandas, matplotlib, python-pptx, jinja2

**KPIs to track:**

- Pack preparation time
- S&OP decision closure rate

**Expected impact:** Prep time from 5 days to 2 hours.

**Risks & mitigation:**

- Wrong numbers if source definitions differ

**Ready-to-use AI prompt:**

```text
ROLE: You are an FMCG S&OP process lead.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Monthly S&OP deck takes analysts 5-6 days of copy-paste from 8 reports.

TASK: Write the structure and automation logic for a monthly S&OP pack: sections, metrics, gap rules, and an executive summary template the AI fills each month.

INPUT DATA AVAILABLE: Demand plan, Production capacity, Inventory, Budget / AOP.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Section list, metric definitions, exception rules, and a fill-in executive summary template.
```

### 5.2 Procurement & Sourcing

**Objective:** Buy raw and packaging material at the best total cost with no supply gaps.

#### PR-01 - Automated Purchase Requisition to PO

**Priority:** P1 - Quick win (score 16) | **Effort:** Medium | **Timeline:** ~8 weeks

**Problem today:** Buyers manually create POs from MRP output; 2-3 day delay and keying errors.

**Automation idea:** MRP shortages auto-convert to POs for contracted items within rules; exceptions go to buyers.

**How it works:**

1. Run MRP nightly
2. Match shortage to rate contract and approved vendor
3. Auto-create PO if within price/quantity tolerance
4. Send PO to vendor portal / email
5. Route exceptions (new vendor, price > contract) to buyer for approval

**Data needed:**

- MRP output
- Rate contracts
- Vendor master
- Lead times

**Systems / tools:** ERP (MM module), RPA (UiPath/Power Automate), Vendor portal  
**Python stack:** pandas, pyrfc / ERP REST API, smtplib

**KPIs to track:**

- PO cycle time
- % touchless POs
- Material shortages

**Expected impact:** 70% touchless POs; PO cycle time from 3 days to same day.

**Risks & mitigation:**

- Wrong master data creates wrong POs

**Ready-to-use AI prompt:**

```text
ROLE: You are an FMCG procurement automation architect.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Buyers manually create POs from MRP output; 2-3 day delay and keying errors.

TASK: Design touchless PR-to-PO rules: eligibility criteria, tolerances, approval matrix, exception handling and audit trail.

INPUT DATA AVAILABLE: MRP output, Rate contracts, Vendor master, Lead times.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Rule table, approval matrix, exception flow, and control checklist.
```

#### PR-02 - Commodity Price Intelligence

**Priority:** P2 - Strategic (score 12) | **Effort:** Medium | **Timeline:** ~6 weeks

**Problem today:** Price moves in sugar, palm oil, wheat, PET and corrugate surprise the business.

**Automation idea:** Daily scraping of commodity indices + AI summary with buy/hold signals and margin impact.

**How it works:**

1. Fetch commodity prices daily from approved data feeds
2. Compute trends, volatility and 30/60/90-day outlook
3. Translate into cost-per-SKU impact via BOM
4. Send weekly buy-timing brief to procurement head

**Data needed:**

- Commodity price feeds
- BOM
- Consumption plan
- Open contracts

**Systems / tools:** Market data feeds, Data warehouse, LLM API  
**Python stack:** pandas, requests, statsmodels

**KPIs to track:**

- Purchase price variance
- Savings vs. market average

**Expected impact:** 1-3% saving on key commodities.

**Risks & mitigation:**

- Treat as decision support, not trading advice

**Ready-to-use AI prompt:**

```text
ROLE: You are a commodity cost analyst for an FMCG manufacturer.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Price moves in sugar, palm oil, wheat, PET and corrugate surprise the business.

TASK: Build the weekly commodity brief: price trend for each key input, BOM-weighted cost impact by brand, risks, and suggested buying approach for procurement to review.

INPUT DATA AVAILABLE: Commodity price feeds, BOM, Consumption plan, Open contracts.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Table of commodities with trend and impact, top 3 risks, and suggested actions for human review.
```

#### PR-03 - Supplier Risk & Performance Scorecard

**Priority:** P1 - Quick win (score 20) | **Effort:** Low | **Timeline:** ~4 weeks

**Problem today:** Supplier issues found only after a line stops.

**Automation idea:** Auto-scorecard on OTIF, quality rejections, price, and risk news alerts.

**How it works:**

1. Pull GRN, QC and PO data
2. Score OTIF, quality, cost, responsiveness
3. Scan news for supplier risk (fire, strike, insolvency)
4. Publish monthly scorecard and alerts

**Data needed:**

- GRN data
- QC results
- PO history
- News feeds

**Systems / tools:** ERP, Power BI, LLM API  
**Python stack:** pandas, requests, plotly

**KPIs to track:**

- Supplier OTIF
- Rejection PPM
- Single-source exposure

**Expected impact:** Fewer line stoppages; stronger negotiation data.

**Risks & mitigation:**

- False alarms from news

**Ready-to-use AI prompt:**

```text
ROLE: You are a supplier quality and risk manager.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Supplier issues found only after a line stops.

TASK: Define a weighted supplier scorecard and risk-alert rules for raw and packaging material suppliers.

INPUT DATA AVAILABLE: GRN data, QC results, PO history, News feeds.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Scorecard weights, rating bands, alert triggers, and monthly review template.
```

### 5.3 Manufacturing & Production

**Objective:** Maximise OEE, minimise downtime, waste and changeover time.

#### MF-01 - Real-time OEE Monitoring

**Priority:** P2 - Strategic (score 15) | **Effort:** High | **Timeline:** ~14 weeks

**Problem today:** OEE calculated manually at shift end; losses not visible in time.

**Automation idea:** IoT sensors/PLC data feed a live OEE dashboard with loss-reason capture and alerts.

**How it works:**

1. Connect PLCs via OPC-UA / MQTT gateway
2. Capture run, stop, speed and reject counts
3. Operator tablet for downtime reason codes
4. Live dashboard + alert when OEE < target
5. Daily loss Pareto auto-emailed to plant head

**Data needed:**

- PLC signals
- Production orders
- Shift roster
- Reject counts

**Systems / tools:** IIoT gateway, MES, Grafana / Power BI, Time-series DB (InfluxDB)  
**Python stack:** asyncua / paho-mqtt, pandas, fastapi

**KPIs to track:**

- OEE %
- Availability
- Performance
- Quality rate
- MTBF / MTTR

**Expected impact:** OEE up 5-12 points.

**Risks & mitigation:**

- Legacy machines without PLC
- Shop-floor adoption

**Ready-to-use AI prompt:**

```text
ROLE: You are a manufacturing excellence (TPM) engineer for FMCG packing lines.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: OEE calculated manually at shift end; losses not visible in time.

TASK: Design a real-time OEE system for filling and packing lines: signals to capture, loss tree, reason codes, alert rules and dashboard layout.

INPUT DATA AVAILABLE: PLC signals, Production orders, Shift roster, Reject counts.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Signal list, six-big-loss tree, reason code master, alert rules, dashboard wireframe.
```

#### MF-02 - Predictive Maintenance

**Priority:** P3 - Later (score 8) | **Effort:** High | **Timeline:** ~16 weeks

**Problem today:** Breakdowns on critical machines cause lost production and overtime.

**Automation idea:** Vibration/temperature/current sensors + anomaly models predict failure days ahead.

**How it works:**

1. Fit sensors on critical assets
2. Stream data to time-series DB
3. Train anomaly models on normal behaviour
4. Raise maintenance work order automatically on anomaly

**Data needed:**

- Sensor data
- Maintenance history
- Asset master

**Systems / tools:** Sensors, CMMS / SAP PM, Time-series DB  
**Python stack:** scikit-learn (IsolationForest), pandas, numpy

**KPIs to track:**

- Unplanned downtime hours
- MTBF
- Maintenance cost

**Expected impact:** Unplanned downtime down 25-40%.

**Risks & mitigation:**

- Sensor cost
- Few failure examples to learn from

**Ready-to-use AI prompt:**

```text
ROLE: You are a reliability engineer.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Breakdowns on critical machines cause lost production and overtime.

TASK: Create a predictive maintenance plan for critical FMCG assets (mixers, fillers, wrappers, boilers, compressors): sensors, failure modes, models, and work-order triggers.

INPUT DATA AVAILABLE: Sensor data, Maintenance history, Asset master.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Asset criticality table, sensor plan, model approach, alert-to-work-order workflow.
```

#### MF-03 - Automated Production Scheduling

**Priority:** P2 - Strategic (score 12) | **Effort:** High | **Timeline:** ~12 weeks

**Problem today:** Schedulers spend hours juggling changeovers, allergens and material availability.

**Automation idea:** Optimisation engine creates sequenced line schedules minimising changeovers.

**How it works:**

1. Take demand plan, stock and material availability
2. Apply line capability, allergen & changeover matrices
3. Solve with optimiser for minimum cost/changeover
4. Planner reviews and releases to MES

**Data needed:**

- Demand plan
- Changeover matrix
- Line capacity
- Material stock

**Systems / tools:** ERP PP/APS, MES  
**Python stack:** OR-Tools, pulp, pandas

**KPIs to track:**

- Schedule adherence
- Changeover time
- Capacity utilisation

**Expected impact:** Changeovers down 15-25%.

**Risks & mitigation:**

- Constraints not documented

**Ready-to-use AI prompt:**

```text
ROLE: You are an operations research specialist in FMCG production planning.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Schedulers spend hours juggling changeovers, allergens and material availability.

TASK: Formulate the production scheduling problem with constraints (allergen sequence, changeover, shelf life, capacity) and give a Python OR-Tools model.

INPUT DATA AVAILABLE: Demand plan, Changeover matrix, Line capacity, Material stock.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Mathematical formulation, constraint list, Python model, and planner review steps.
```

### 5.4 Quality & Food Safety

**Objective:** Zero defects reaching the market; full compliance and traceability.

#### QA-01 - Computer-Vision Inline Inspection

**Priority:** P2 - Strategic (score 15) | **Effort:** High | **Timeline:** ~12 weeks

**Problem today:** Manual visual checks miss label, seal, fill-level and print defects.

**Automation idea:** Cameras + AI model detect defects at line speed and auto-reject.

**How it works:**

1. Install cameras at labeller/capper/coder
2. Collect and label defect images
3. Train detection model
4. Integrate reject mechanism
5. Log every defect with image for traceability

**Data needed:**

- Product images
- Defect catalogue
- Batch data

**Systems / tools:** Industrial cameras, Edge device (Jetson), MES  
**Python stack:** opencv-python, ultralytics (YOLO), pytorch

**KPIs to track:**

- Defect escape rate
- Customer complaints PPM
- False reject %

**Expected impact:** Defect escapes down 80%+.

**Risks & mitigation:**

- Lighting variation
- False rejects

**Ready-to-use AI prompt:**

```text
ROLE: You are a machine-vision quality engineer.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Manual visual checks miss label, seal, fill-level and print defects.

TASK: Specify a vision inspection system for FMCG packs: defect types, camera placement, image dataset plan, model choice, accept/reject logic.

INPUT DATA AVAILABLE: Product images, Defect catalogue, Batch data.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Defect matrix, hardware spec, dataset plan, model pipeline, validation protocol.
```

#### QA-02 - Digital Batch Records & CoA Automation

**Priority:** P1 - Quick win (score 16) | **Effort:** Medium | **Timeline:** ~8 weeks

**Problem today:** Paper batch records and manual Certificates of Analysis slow release and audits.

**Automation idea:** Digital checklists capture QC results; CoA auto-generated and batch released on pass.

**How it works:**

1. QC results entered on tablet / LIMS
2. Rules check specs automatically
3. Generate CoA PDF
4. Auto-release or hold batch in ERP

**Data needed:**

- QC specifications
- Test results
- Batch master

**Systems / tools:** LIMS, ERP QM, Document system  
**Python stack:** pandas, reportlab / weasyprint, jinja2

**KPIs to track:**

- Batch release time
- Audit findings

**Expected impact:** Release time down 50%; paperless audits.

**Risks & mitigation:**

- Regulatory validation of digital records

**Ready-to-use AI prompt:**

```text
ROLE: You are a QA head in a food/FMCG plant.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Paper batch records and manual Certificates of Analysis slow release and audits.

TASK: Design a digital batch record and CoA automation with spec checks, deviation workflow and audit trail.

INPUT DATA AVAILABLE: QC specifications, Test results, Batch master.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Data fields, spec rule table, deviation workflow, CoA template.
```

#### QA-03 - Complaint Analytics & Recall Readiness

**Priority:** P1 - Quick win (score 20) | **Effort:** Medium | **Timeline:** ~8 weeks

**Problem today:** Consumer complaints sit in emails; recall traceability takes days.

**Automation idea:** AI classifies complaints, links to batch, and runs one-click trace forward/back.

**How it works:**

1. Collect complaints from call centre, email, social, e-com reviews
2. AI classifies by defect type and severity
3. Link to batch via code on pack
4. Trigger CAPA when threshold crossed
5. Mock recall: trace batch to all distributors in minutes

**Data needed:**

- Complaints
- Batch genealogy
- Dispatch records

**Systems / tools:** CRM, ERP, LLM API  
**Python stack:** pandas, transformers / LLM API, networkx

**KPIs to track:**

- Complaints per million units
- Traceability time
- CAPA closure

**Expected impact:** Traceability from days to under 1 hour.

**Risks & mitigation:**

- Missing batch codes on complaints

**Ready-to-use AI prompt:**

```text
ROLE: You are a consumer-complaint and recall manager.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Consumer complaints sit in emails; recall traceability takes days.

TASK: Create a complaint taxonomy, severity rules, CAPA triggers, and a mock-recall procedure.

INPUT DATA AVAILABLE: Complaints, Batch genealogy, Dispatch records.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Taxonomy table, severity matrix, escalation flow, recall checklist.
```

### 5.5 Inventory & Warehouse

**Objective:** Right stock, right place, FEFO, minimum expiry and damage.

#### WH-01 - Auto Replenishment for Depots

**Priority:** P1 - Quick win (score 20) | **Effort:** Medium | **Timeline:** ~8 weeks

**Problem today:** Depot stock transfers planned by phone and Excel; some depots overstocked, others empty.

**Automation idea:** Min-max / DRP engine auto-creates stock-transfer orders from plants to depots.

**How it works:**

1. Compute safety stock per SKU-depot from forecast and lead time
2. Calculate replenishment need daily
3. Build full-truck loads
4. Create STOs in ERP for planner approval

**Data needed:**

- Forecast
- Stock on hand
- In-transit
- Lead times
- Truck capacities

**Systems / tools:** ERP, WMS, Data warehouse  
**Python stack:** pandas, numpy, scipy

**KPIs to track:**

- Fill rate
- Days of cover
- Truck utilisation

**Expected impact:** Fill rate +5-8 pts; inventory -15%.

**Risks & mitigation:**

- Wrong lead times

**Ready-to-use AI prompt:**

```text
ROLE: You are a distribution requirements planning expert.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Depot stock transfers planned by phone and Excel; some depots overstocked, others empty.

TASK: Design depot replenishment logic: safety stock formula, reorder point, truck-load building and exception rules.

INPUT DATA AVAILABLE: Forecast, Stock on hand, In-transit, Lead times, Truck capacities.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Formulas, worked example, Python pseudocode, exception list.
```

#### WH-02 - Near-Expiry Stock Alerts & Liquidation

**Priority:** P1 - Quick win (score 25) | **Effort:** Low | **Timeline:** ~3 weeks

**Problem today:** Expired stock write-offs of 1-2% of sales.

**Automation idea:** Daily FEFO check flags stock nearing expiry and suggests liquidation channel.

**How it works:**

1. Scan batch-wise stock with expiry
2. Flag SKUs < 40% shelf life
3. Suggest action: transfer, scheme, institutional sale, donation
4. Track until resolved

**Data needed:**

- Batch stock
- Shelf life
- Sales velocity

**Systems / tools:** WMS, ERP, Email / WhatsApp Business  
**Python stack:** pandas, smtplib

**KPIs to track:**

- Expiry write-off %
- Near-expiry value

**Expected impact:** Write-offs down 30-50%.

**Risks & mitigation:**

- Distributor stock not visible

**Ready-to-use AI prompt:**

```text
ROLE: You are an inventory health controller.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Expired stock write-offs of 1-2% of sales.

TASK: Create rules for near-expiry detection and a liquidation decision tree with responsible owners.

INPUT DATA AVAILABLE: Batch stock, Shelf life, Sales velocity.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Rule table, decision tree, alert message template, weekly report format.
```

#### WH-03 - Warehouse Automation (WMS + Scanning)

**Priority:** P2 - Strategic (score 12) | **Effort:** High | **Timeline:** ~16 weeks

**Problem today:** Manual picking errors and slow dispatch.

**Automation idea:** Barcode/RFID scanning, system-directed putaway, pick-path optimisation.

**How it works:**

1. Barcode every pallet/case
2. System-directed putaway by velocity
3. Wave picking with optimised path
4. Scan-to-load verification

**Data needed:**

- Item master
- Bin master
- Orders

**Systems / tools:** WMS, Handheld scanners, RFID  
**Python stack:** OR-Tools (routing), pandas

**KPIs to track:**

- Pick accuracy
- Orders per hour
- Dock-to-stock time

**Expected impact:** Pick accuracy > 99.8%; productivity +25%.

**Risks & mitigation:**

- Change management on floor

**Ready-to-use AI prompt:**

```text
ROLE: You are a warehouse operations consultant.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Manual picking errors and slow dispatch.

TASK: Plan a WMS and scanning rollout for an FMCG depot including slotting logic and pick-path rules.

INPUT DATA AVAILABLE: Item master, Bin master, Orders.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Process maps, slotting rules, hardware list, rollout phases.
```

### 5.6 Logistics & Distribution

**Objective:** Deliver on time and in full at the lowest cost per case.

#### LG-01 - Route & Load Optimisation

**Priority:** P1 - Quick win (score 20) | **Effort:** Medium | **Timeline:** ~8 weeks

**Problem today:** Routes planned from experience; trucks half-full.

**Automation idea:** Daily optimiser builds routes and loads using orders, geo-locations and vehicle capacity.

**How it works:**

1. Import orders and customer geo-coordinates
2. Apply time windows, vehicle types, weight/volume limits
3. Solve vehicle routing problem
4. Push trip sheets to driver app

**Data needed:**

- Orders
- Customer locations
- Fleet
- Time windows

**Systems / tools:** TMS, Maps API, Driver app  
**Python stack:** OR-Tools, geopy, folium

**KPIs to track:**

- Cost per case
- Truck utilisation
- OTIF

**Expected impact:** Freight cost down 8-15%.

**Risks & mitigation:**

- Inaccurate addresses

**Ready-to-use AI prompt:**

```text
ROLE: You are a logistics optimisation expert.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Routes planned from experience; trucks half-full.

TASK: Build a vehicle routing model with capacity and time windows for FMCG secondary distribution and give Python OR-Tools code.

INPUT DATA AVAILABLE: Orders, Customer locations, Fleet, Time windows.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Model description, Python code, output trip-sheet format, KPIs.
```

#### LG-02 - Freight Invoice Audit

**Priority:** P1 - Quick win (score 20) | **Effort:** Low | **Timeline:** ~4 weeks

**Problem today:** Transporter bills checked manually; overbilling leaks 2-4%.

**Automation idea:** Bills auto-matched to contracted rates, trips and PODs.

**How it works:**

1. Read invoices (OCR/e-invoice)
2. Match trip, rate card, detention, toll
3. Auto-approve matches, flag variances
4. Post to finance

**Data needed:**

- Freight invoices
- Rate cards
- Trip data
- POD

**Systems / tools:** OCR / IDP, ERP, TMS  
**Python stack:** pdfplumber, pandas, rapidfuzz

**KPIs to track:**

- Overbilling recovered
- Invoice processing time

**Expected impact:** 2-4% freight spend recovered.

**Risks & mitigation:**

- Rate cards not digitised

**Ready-to-use AI prompt:**

```text
ROLE: You are a logistics finance auditor.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Transporter bills checked manually; overbilling leaks 2-4%.

TASK: Design freight bill audit rules and a variance report for transporter invoices.

INPUT DATA AVAILABLE: Freight invoices, Rate cards, Trip data, POD.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Matching rules, tolerance table, variance report columns, dispute email template.
```

#### LG-03 - Shipment Tracking & ePOD

**Priority:** P1 - Quick win (score 16) | **Effort:** Medium | **Timeline:** ~6 weeks

**Problem today:** Customers call to ask where orders are; POD paper lost, delaying collections.

**Automation idea:** GPS tracking, ETA alerts and photo-based electronic proof of delivery.

**How it works:**

1. Track vehicles via GPS/telematics
2. Send ETA to customer automatically
3. Driver captures ePOD photo + signature
4. ePOD triggers invoice closure

**Data needed:**

- GPS feeds
- Orders
- Customer contacts

**Systems / tools:** Telematics, Driver app, WhatsApp Business API  
**Python stack:** fastapi, requests

**KPIs to track:**

- On-time delivery
- POD turnaround
- Where-is-my-order calls

**Expected impact:** POD time from 10 days to same day.

**Risks & mitigation:**

- Driver adoption

**Ready-to-use AI prompt:**

```text
ROLE: You are a transport control-tower designer.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Customers call to ask where orders are; POD paper lost, delaying collections.

TASK: Define tracking events, ETA alerts, ePOD flow and exception escalation.

INPUT DATA AVAILABLE: GPS feeds, Orders, Customer contacts.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Event list, alert templates, ePOD data fields, escalation matrix.
```

### 5.7 Sales & Distributor Management

**Objective:** Grow numeric and weighted distribution; drive secondary sales.

#### SL-01 - AI Suggested Order for Retailers

**Priority:** P1 - Quick win (score 20) | **Effort:** Medium | **Timeline:** ~10 weeks

**Problem today:** Salesmen take orders from memory; must-sell SKUs missed.

**Automation idea:** Sales app recommends order per outlet using purchase history, outlet type and focus SKUs.

**How it works:**

1. Analyse outlet purchase history
2. Recommend SKUs and quantities (reorder + cross-sell)
3. Show in salesman app before visit
4. Track acceptance and learn

**Data needed:**

- Outlet sales history
- Outlet master
- Focus SKU list
- Schemes

**Systems / tools:** DMS / SFA app, Data warehouse  
**Python stack:** pandas, implicit / scikit-learn, fastapi

**KPIs to track:**

- Lines per call
- Strike rate
- Average order value

**Expected impact:** Lines per call +15-25%; AOV +8-12%.

**Risks & mitigation:**

- Poor outlet data hygiene

**Ready-to-use AI prompt:**

```text
ROLE: You are a retail sales analytics expert for General Trade.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Salesmen take orders from memory; must-sell SKUs missed.

TASK: Design a suggested-order engine: features, recommendation logic, must-sell rules, and how it shows in the salesman app.

INPUT DATA AVAILABLE: Outlet sales history, Outlet master, Focus SKU list, Schemes.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Logic description, feature list, Python pseudocode, app screen spec, A/B test plan.
```

#### SL-02 - Distributor Claims Automation

**Priority:** P1 - Quick win (score 20) | **Effort:** Medium | **Timeline:** ~8 weeks

**Problem today:** Scheme/damage claims settled in 60-90 days; disputes hurt distributor ROI.

**Automation idea:** Claims auto-validated against scheme rules and secondary sales; credit notes generated.

**How it works:**

1. Distributor submits claim in DMS
2. System validates against scheme and invoices
3. Auto-approve within tolerance
4. Generate credit note in ERP

**Data needed:**

- Scheme master
- Secondary invoices
- Claims

**Systems / tools:** DMS, ERP, RPA  
**Python stack:** pandas, pydantic

**KPIs to track:**

- Claim settlement days
- Claim leakage %

**Expected impact:** Settlement from 75 to 10 days; leakage down.

**Risks & mitigation:**

- Schemes written ambiguously

**Ready-to-use AI prompt:**

```text
ROLE: You are a sales finance controller.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Scheme/damage claims settled in 60-90 days; disputes hurt distributor ROI.

TASK: Create claim validation rules for scheme, damage, display and price-drop claims.

INPUT DATA AVAILABLE: Scheme master, Secondary invoices, Claims.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Claim types, validation rules, evidence required, approval matrix.
```

#### SL-03 - Daily Sales Performance Digest

**Priority:** P1 - Quick win (score 20) | **Effort:** Low | **Timeline:** ~3 weeks

**Problem today:** Managers wait for month-end MIS; no daily coaching.

**Automation idea:** Automated daily WhatsApp/email digest per manager with targets, gaps and AI coaching tips.

**How it works:**

1. Pull yesterday's sales by territory
2. Compare with target and last year
3. AI writes 5-line digest with top actions
4. Send at 8 AM

**Data needed:**

- Secondary sales
- Targets
- Beat plans

**Systems / tools:** DMS, WhatsApp Business API / email, LLM API  
**Python stack:** pandas, jinja2, requests

**KPIs to track:**

- Target achievement
- Beat adherence

**Expected impact:** Faster corrective action; 2-4% sales uplift.

**Risks & mitigation:**

- Message fatigue

**Ready-to-use AI prompt:**

```text
ROLE: You are a regional sales manager coach.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Managers wait for month-end MIS; no daily coaching.

TASK: Write the daily digest template: KPIs to show, exception rules, and AI coaching tips logic.

INPUT DATA AVAILABLE: Secondary sales, Targets, Beat plans.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Message template with placeholders, exception rules, 10 example coaching tips.
```

#### SL-04 - Retail Execution with Image Recognition

**Priority:** P2 - Strategic (score 12) | **Effort:** High | **Timeline:** ~14 weeks

**Problem today:** Shelf share, planogram and visibility checked manually and unreliably.

**Automation idea:** Salesman photographs shelf; AI counts facings, checks planogram, price and out-of-stock.

**How it works:**

1. Salesman snaps shelf photo
2. Image recognition identifies SKUs and competitors
3. Compute share of shelf and OSA
4. Score outlet and trigger incentive

**Data needed:**

- Shelf images
- Planograms
- SKU image library

**Systems / tools:** SFA app, IR vendor or custom model  
**Python stack:** ultralytics (YOLO), opencv-python

**KPIs to track:**

- Share of shelf
- On-shelf availability
- Planogram compliance

**Expected impact:** Visibility spend ROI measurable; OSA +5 pts.

**Risks & mitigation:**

- Image quality
- Model upkeep for new packs

**Ready-to-use AI prompt:**

```text
ROLE: You are a retail execution (perfect store) lead.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Shelf share, planogram and visibility checked manually and unreliably.

TASK: Define a perfect-store scorecard using image recognition: KPIs, weights, thresholds and incentive link.

INPUT DATA AVAILABLE: Shelf images, Planograms, SKU image library.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Scorecard, KPI definitions, photo guidelines, incentive slabs.
```

### 5.8 Marketing & Trade Promotions

**Objective:** Spend marketing and trade money where it earns the best return.

#### MK-01 - Trade Promotion Optimisation (TPO)

**Priority:** P2 - Strategic (score 15) | **Effort:** High | **Timeline:** ~14 weeks

**Problem today:** 10-20% of revenue spent on trade promotions with little ROI evidence.

**Automation idea:** Post-event analysis + uplift models predict and rank promotions by ROI.

**How it works:**

1. Tag every promotion with mechanics and cost
2. Measure baseline vs. uplift
3. Model cannibalisation and post-promo dip
4. Simulate future promotions before approval

**Data needed:**

- Promotion calendar
- Sales
- Trade spend
- Pricing

**Systems / tools:** TPM tool, Data warehouse  
**Python stack:** pandas, statsmodels, lightgbm

**KPIs to track:**

- Promotion ROI
- Incremental volume
- Trade spend % of sales

**Expected impact:** Trade spend efficiency +10-20%.

**Risks & mitigation:**

- Baseline hard to estimate

**Ready-to-use AI prompt:**

```text
ROLE: You are a revenue growth management (RGM) analyst.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: 10-20% of revenue spent on trade promotions with little ROI evidence.

TASK: Build a promotion post-evaluation and simulation method: baseline, uplift, cannibalisation, ROI formula.

INPUT DATA AVAILABLE: Promotion calendar, Sales, Trade spend, Pricing.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Methodology, formulas, Python approach, promotion ranking table template.
```

#### MK-02 - AI Content Factory

**Priority:** P1 - Quick win (score 20) | **Effort:** Low | **Timeline:** ~4 weeks

**Problem today:** Agencies take weeks for product copy, social posts and e-com listings.

**Automation idea:** LLM generates on-brand copy, translations and listing content with human review.

**How it works:**

1. Load brand guidelines and claims allowed
2. Generate copy variants per channel/language
3. Compliance check for claims
4. Human approval then publish

**Data needed:**

- Brand guidelines
- Product specs
- Approved claims

**Systems / tools:** LLM API, DAM, Social scheduler  
**Python stack:** anthropic / LLM SDK, jinja2

**KPIs to track:**

- Content turnaround
- Engagement rate
- Agency cost

**Expected impact:** Content time from weeks to days; cost -40%.

**Risks & mitigation:**

- Unapproved health claims
- Brand tone drift

**Ready-to-use AI prompt:**

```text
ROLE: You are a brand copywriter for FMCG products.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Agencies take weeks for product copy, social posts and e-com listings.

TASK: Create product listing content and 5 social posts per SKU within brand voice and approved claims only.

INPUT DATA AVAILABLE: Brand guidelines, Product specs, Approved claims.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Title, bullets, description, keywords, 5 social posts, list of claims used.
```

#### MK-03 - Social Listening & Consumer Insights

**Priority:** P1 - Quick win (score 16) | **Effort:** Medium | **Timeline:** ~6 weeks

**Problem today:** Consumer sentiment checked only through yearly surveys.

**Automation idea:** Continuous analysis of reviews and social mentions for sentiment, themes and competitor moves.

**How it works:**

1. Collect reviews from e-com and social (via approved APIs)
2. Classify sentiment and themes
3. Detect spikes
4. Weekly insight report

**Data needed:**

- Reviews
- Social mentions
- Ratings

**Systems / tools:** Social listening tool, LLM API  
**Python stack:** pandas, transformers, bertopic

**KPIs to track:**

- Net sentiment
- Rating trend
- Share of voice

**Expected impact:** Faster product fixes and campaign insight.

**Risks & mitigation:**

- Platform terms of use

**Ready-to-use AI prompt:**

```text
ROLE: You are a consumer insights manager.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Consumer sentiment checked only through yearly surveys.

TASK: Analyse consumer reviews: extract themes, sentiment by attribute (taste, pack, price) and actions.

INPUT DATA AVAILABLE: Reviews, Social mentions, Ratings.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Theme table with sentiment, top 5 issues, top 5 praises, recommended actions.
```

### 5.9 E-commerce & Modern Trade

**Objective:** Win online and in key accounts with availability, content and price.

#### EC-01 - Digital Shelf Monitoring

**Priority:** P1 - Quick win (score 16) | **Effort:** Medium | **Timeline:** ~6 weeks

**Problem today:** Out-of-stock, wrong price and poor search rank on marketplaces go unnoticed.

**Automation idea:** Daily tracking of availability, price, rank, ratings and content across platforms.

**How it works:**

1. Collect data via platform APIs / approved providers
2. Compare to target price and content
3. Alert key account manager on gaps
4. Weekly digital-shelf scorecard

**Data needed:**

- Marketplace data
- Target price list
- Content master

**Systems / tools:** Digital-shelf tool, Data warehouse  
**Python stack:** pandas, requests

**KPIs to track:**

- Online availability
- Search rank
- Price compliance

**Expected impact:** Online sales +5-10%.

**Risks & mitigation:**

- Platform terms of use

**Ready-to-use AI prompt:**

```text
ROLE: You are an e-commerce key account manager.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Out-of-stock, wrong price and poor search rank on marketplaces go unnoticed.

TASK: Define digital shelf KPIs, alert rules and weekly scorecard for marketplaces and quick commerce.

INPUT DATA AVAILABLE: Marketplace data, Target price list, Content master.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: KPI list, alert thresholds, scorecard layout, action playbook.
```

#### EC-02 - PO & Invoice Automation for Modern Trade

**Priority:** P1 - Quick win (score 20) | **Effort:** Low | **Timeline:** ~5 weeks

**Problem today:** Key account POs arrive as PDFs/emails and are keyed manually.

**Automation idea:** PO extraction, auto sales order creation, ASN and e-invoice generation.

**How it works:**

1. Read PO from email/portal
2. Extract lines with IDP
3. Validate price/SKU mapping
4. Create sales order in ERP
5. Send ASN and invoice

**Data needed:**

- POs
- Customer SKU mapping
- Price agreements

**Systems / tools:** IDP/OCR, ERP, EDI  
**Python stack:** pdfplumber, pandas, rapidfuzz

**KPIs to track:**

- Order processing time
- Order errors
- Fill rate

**Expected impact:** Order entry time down 80%.

**Risks & mitigation:**

- PO format changes

**Ready-to-use AI prompt:**

```text
ROLE: You are an order-to-cash automation specialist.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Key account POs arrive as PDFs/emails and are keyed manually.

TASK: Design an automated PO-to-invoice flow for modern trade customers with validations and exception handling.

INPUT DATA AVAILABLE: POs, Customer SKU mapping, Price agreements.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Flow steps, validation rules, exception queue design, KPI list.
```

### 5.10 Customer & Consumer Service

**Objective:** Fast, consistent answers to distributors, retailers and consumers.

#### CS-01 - AI Chatbot for Distributors & Retailers

**Priority:** P1 - Quick win (score 16) | **Effort:** Medium | **Timeline:** ~8 weeks

**Problem today:** Sales office flooded with calls on order status, schemes, ledger balance.

**Automation idea:** WhatsApp/Web bot answers from live ERP/DMS data; hands over to humans when needed.

**How it works:**

1. Connect bot to order, ledger and scheme APIs
2. Authenticate user by registered number
3. Answer FAQs and data queries
4. Escalate complex issues with full context

**Data needed:**

- Orders
- Ledgers
- Schemes
- FAQs

**Systems / tools:** WhatsApp Business API, LLM API, CRM  
**Python stack:** fastapi, anthropic / LLM SDK, redis

**KPIs to track:**

- Self-service rate
- Response time
- CSAT

**Expected impact:** 60% of queries self-served.

**Risks & mitigation:**

- Wrong answers if data stale
- Data privacy

**Ready-to-use AI prompt:**

```text
ROLE: You are a customer-service bot designer for FMCG distributors.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Sales office flooded with calls on order status, schemes, ledger balance.

TASK: Design intents, answer sources, guardrails and escalation rules for a distributor/retailer chatbot.

INPUT DATA AVAILABLE: Orders, Ledgers, Schemes, FAQs.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Intent list, data source per intent, sample conversations, guardrails, escalation rules.
```

### 5.11 Finance & Accounts

**Objective:** Faster close, accurate margins, tight cash control.

#### FN-01 - Accounts Payable Invoice Automation

**Priority:** P1 - Quick win (score 20) | **Effort:** Medium | **Timeline:** ~8 weeks

**Problem today:** Thousands of vendor invoices keyed manually; late-payment penalties.

**Automation idea:** OCR/e-invoice ingestion, 3-way match (PO-GRN-Invoice), auto-posting.

**How it works:**

1. Capture invoice from email/portal
2. Extract fields
3. 3-way match
4. Auto-post if match, route exceptions
5. Schedule payment by terms

**Data needed:**

- Invoices
- POs
- GRNs
- Vendor master

**Systems / tools:** IDP/OCR, ERP FI, RPA  
**Python stack:** pdfplumber, pandas

**KPIs to track:**

- Cost per invoice
- % touchless
- Early-payment discount captured

**Expected impact:** 70-80% touchless; cost per invoice -60%.

**Risks & mitigation:**

- Poor-quality scans

**Ready-to-use AI prompt:**

```text
ROLE: You are an AP automation lead.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Thousands of vendor invoices keyed manually; late-payment penalties.

TASK: Design 3-way match rules, tolerances, exception categories and approval workflow.

INPUT DATA AVAILABLE: Invoices, POs, GRNs, Vendor master.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Match rules, tolerance table, exception codes, workflow diagram in text.
```

#### FN-02 - Collections & Credit Risk

**Priority:** P1 - Quick win (score 20) | **Effort:** Low | **Timeline:** ~5 weeks

**Problem today:** Distributor overdues rise; credit limits not reviewed.

**Automation idea:** Credit scoring + automated reminders + order block rules.

**How it works:**

1. Score distributors on payment behaviour and sales
2. Send reminders before/after due date
3. Suggest credit limit changes
4. Auto-hold orders beyond rule (with override)

**Data needed:**

- AR ledger
- Payment history
- Sales trend

**Systems / tools:** ERP, WhatsApp/email, Payment gateway  
**Python stack:** pandas, scikit-learn

**KPIs to track:**

- DSO
- Overdue %
- Bad debt

**Expected impact:** DSO down 5-10 days.

**Risks & mitigation:**

- Relationship sensitivity

**Ready-to-use AI prompt:**

```text
ROLE: You are a credit control manager.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Distributor overdues rise; credit limits not reviewed.

TASK: Create a distributor credit scoring model and collections cadence with message templates.

INPUT DATA AVAILABLE: AR ledger, Payment history, Sales trend.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Score factors and weights, risk bands, actions per band, reminder templates.
```

#### FN-03 - Automated Month-End Close & Margin Analytics

**Priority:** P2 - Strategic (score 12) | **Effort:** Medium | **Timeline:** ~10 weeks

**Problem today:** Close takes 8-10 days; SKU profitability unknown.

**Automation idea:** Automated reconciliations, accruals, and SKU/customer P&L.

**How it works:**

1. Auto bank & intercompany reconciliation
2. Accrual calculations from rules
3. Allocate costs to SKU/channel
4. Publish SKU-customer P&L

**Data needed:**

- GL
- Bank statements
- Cost centres
- Sales

**Systems / tools:** ERP, Data warehouse, Power BI  
**Python stack:** pandas, rapidfuzz

**KPIs to track:**

- Days to close
- Reconciliation breaks
- SKU margin visibility

**Expected impact:** Close from 10 to 4 days.

**Risks & mitigation:**

- Allocation logic disputes

**Ready-to-use AI prompt:**

```text
ROLE: You are an FP&A and controllership expert.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Close takes 8-10 days; SKU profitability unknown.

TASK: Design a fast-close checklist and SKU x customer profitability model.

INPUT DATA AVAILABLE: GL, Bank statements, Cost centres, Sales.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Close calendar, automation list, allocation drivers, P&L layout.
```

### 5.12 Human Resources

**Objective:** Hire fast, pay right, keep frontline sales and plant teams engaged.

#### HR-01 - Frontline Hiring Automation

**Priority:** P2 - Strategic (score 15) | **Effort:** Low | **Timeline:** ~5 weeks

**Problem today:** High attrition in salesmen and plant workers; slow hiring.

**Automation idea:** Automated job posting, CV screening, WhatsApp interview scheduling and onboarding.

**How it works:**

1. Post jobs to boards
2. Screen CVs against criteria (with human review)
3. Schedule interviews automatically
4. Digital onboarding documents

**Data needed:**

- Job descriptions
- Applications

**Systems / tools:** ATS, WhatsApp Business API, LLM API  
**Python stack:** pandas, LLM SDK

**KPIs to track:**

- Time to hire
- Cost per hire
- 90-day attrition

**Expected impact:** Time to hire down 40%.

**Risks & mitigation:**

- Bias in screening - keep humans in decision

**Ready-to-use AI prompt:**

```text
ROLE: You are a talent acquisition lead.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: High attrition in salesmen and plant workers; slow hiring.

TASK: Create fair screening criteria and interview questions for FMCG sales representatives.

INPUT DATA AVAILABLE: Job descriptions, Applications.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Criteria table, 10 interview questions, scoring rubric, bias safeguards.
```

#### HR-02 - Sales Incentive Calculation

**Priority:** P1 - Quick win (score 20) | **Effort:** Low | **Timeline:** ~4 weeks

**Problem today:** Incentives computed in Excel; disputes and delays every month.

**Automation idea:** Rule engine computes incentives from DMS data with transparent statements.

**How it works:**

1. Encode incentive scheme rules
2. Pull achievement data
3. Compute payout
4. Publish statements to app
5. Send to payroll

**Data needed:**

- Targets
- Achievement
- Scheme rules

**Systems / tools:** DMS, HRMS / Payroll  
**Python stack:** pandas, pydantic

**KPIs to track:**

- Payout time
- Disputes

**Expected impact:** Payout on day 3 instead of day 20.

**Risks & mitigation:**

- Scheme complexity

**Ready-to-use AI prompt:**

```text
ROLE: You are a sales compensation analyst.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Incentives computed in Excel; disputes and delays every month.

TASK: Convert this incentive scheme into precise rules and a calculation example.

INPUT DATA AVAILABLE: Targets, Achievement, Scheme rules.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Rule table, formula, worked example, statement layout.
```

### 5.13 Regulatory, Compliance & Sustainability

**Objective:** Stay compliant on tax, labelling, EPR and ESG with less effort.

#### RC-01 - Label & Artwork Compliance Check

**Priority:** P1 - Quick win (score 20) | **Effort:** Low | **Timeline:** ~5 weeks

**Problem today:** Artwork errors (FSSAI/legal metrology/allergen) cause recalls and fines.

**Automation idea:** AI checks artwork text against regulations and master data before approval.

**How it works:**

1. Extract text from artwork PDF
2. Compare with spec: ingredients, nutrition, MRP, allergens
3. Check mandatory declarations
4. Report gaps to regulatory team

**Data needed:**

- Artwork files
- Product specs
- Regulatory checklist

**Systems / tools:** Artwork management, LLM API  
**Python stack:** pdfplumber, pytesseract, LLM SDK

**KPIs to track:**

- Artwork errors
- Approval cycle time

**Expected impact:** Artwork errors down 90%.

**Risks & mitigation:**

- Regulation changes - keep checklist updated

**Ready-to-use AI prompt:**

```text
ROLE: You are a food regulatory affairs specialist.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Artwork errors (FSSAI/legal metrology/allergen) cause recalls and fines.

TASK: Check this label text against the mandatory labelling checklist and the product spec; list every gap.

INPUT DATA AVAILABLE: Artwork files, Product specs, Regulatory checklist.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Checklist table (item, required, found, pass/fail), gap list, suggested corrections.
```

#### RC-02 - Tax & Statutory Filing Automation

**Priority:** P1 - Quick win (score 20) | **Effort:** Low | **Timeline:** ~4 weeks

**Problem today:** GST/e-way bill/TDS reconciliation is manual and error-prone.

**Automation idea:** Automated reconciliation of returns vs. books with vendor follow-ups.

**How it works:**

1. Download returns data
2. Reconcile with purchase register
3. Flag mismatches
4. Email vendors for correction

**Data needed:**

- Tax portal data
- Purchase register

**Systems / tools:** GST suvidha provider, ERP  
**Python stack:** pandas, rapidfuzz

**KPIs to track:**

- Input credit lost
- Filing timeliness

**Expected impact:** Recover 0.5-1% of input credit.

**Risks & mitigation:**

- Law changes

**Ready-to-use AI prompt:**

```text
ROLE: You are an indirect tax manager.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: GST/e-way bill/TDS reconciliation is manual and error-prone.

TASK: Design reconciliation logic between tax-portal data and purchase register.

INPUT DATA AVAILABLE: Tax portal data, Purchase register.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Matching keys, mismatch categories, vendor email template, monthly report.
```

#### RC-03 - EPR & ESG Data Automation

**Priority:** P2 - Strategic (score 12) | **Effort:** Medium | **Timeline:** ~8 weeks

**Problem today:** Plastic EPR, energy, water and emissions data collected by email from sites.

**Automation idea:** Sensors and forms feed an ESG data hub with automatic reports.

**How it works:**

1. Collect plastic packaging sold by SKU
2. Capture energy/water meters
3. Compute emissions (Scope 1, 2)
4. Generate EPR and ESG reports

**Data needed:**

- Packaging BOM
- Sales
- Meter readings
- Fuel bills

**Systems / tools:** ESG platform, IoT meters  
**Python stack:** pandas

**KPIs to track:**

- Plastic EPR compliance
- Energy per tonne
- CO2e per tonne

**Expected impact:** Audit-ready ESG data.

**Risks & mitigation:**

- Data gaps at sites

**Ready-to-use AI prompt:**

```text
ROLE: You are an ESG reporting manager.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Plastic EPR, energy, water and emissions data collected by email from sites.

TASK: Define the ESG and EPR data model, calculation methods and report outline.

INPUT DATA AVAILABLE: Packaging BOM, Sales, Meter readings, Fuel bills.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Data fields, formulas, report outline, data owner list.
```

### 5.14 IT, Data & AI Platform

**Objective:** Provide the data foundation, integration and governance for all automations.

#### IT-01 - Unified Data Platform

**Priority:** P2 - Strategic (score 15) | **Effort:** High | **Timeline:** ~16 weeks

**Problem today:** Data scattered in ERP, DMS, Excel and vendor tools; no single truth.

**Automation idea:** Cloud data warehouse with automated pipelines and a shared KPI layer.

**How it works:**

1. Connect sources (ERP, DMS, SFA, TMS, WMS, e-com)
2. Nightly/real-time ingestion
3. Clean, model (dimensions/facts)
4. Define standard KPI definitions
5. Access controls

**Data needed:**

- All source systems

**Systems / tools:** Snowflake / BigQuery / Postgres, Airflow / dbt, Power BI  
**Python stack:** sqlalchemy, dbt, airflow, great_expectations

**KPIs to track:**

- Data freshness
- Data quality score
- Report adoption

**Expected impact:** Foundation for every use case.

**Risks & mitigation:**

- Master data quality

**Ready-to-use AI prompt:**

```text
ROLE: You are an FMCG data architect.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Data scattered in ERP, DMS, Excel and vendor tools; no single truth.

TASK: Design the target data platform: sources, layers, core data model (sales, stock, outlet, SKU), and governance.

INPUT DATA AVAILABLE: All source systems.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Architecture layers, entity list, pipeline schedule, governance roles.
```

#### IT-02 - Master Data Governance

**Priority:** P1 - Quick win (score 16) | **Effort:** Medium | **Timeline:** ~8 weeks

**Problem today:** Duplicate outlets, wrong SKU attributes, inconsistent hierarchies.

**Automation idea:** Automated data quality rules, duplicate detection and approval workflow for new masters.

**How it works:**

1. Define mandatory fields and rules
2. Detect duplicates with fuzzy matching
3. Workflow for creation/changes
4. Data quality dashboard

**Data needed:**

- Customer, SKU, vendor masters

**Systems / tools:** MDG tool / custom, Data warehouse  
**Python stack:** rapidfuzz, pandas, great_expectations

**KPIs to track:**

- Duplicate %
- Completeness %
- Master creation time

**Expected impact:** Data quality > 98%.

**Risks & mitigation:**

- Ownership unclear

**Ready-to-use AI prompt:**

```text
ROLE: You are a master data governance lead.

CONTEXT: Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa
Problem today: Duplicate outlets, wrong SKU attributes, inconsistent hierarchies.

TASK: Write data quality rules and duplicate-detection logic for outlet and SKU masters.

INPUT DATA AVAILABLE: Customer, SKU, vendor masters.

CONSTRAINTS: Be specific to FMCG in India; state assumptions; flag data gaps; keep human approval for financial or customer-facing actions; comply with local tax, labelling and data-privacy law.

OUTPUT FORMAT: Rule list, matching logic, workflow, DQ dashboard metrics.
```

## 6. Implementation Roadmap

**Phase 0 - Foundation (Month 0-2)**

- Set up Automation CoE (owner, analysts, IT)
- Inventory processes and pain points
- Stand up data platform & master data clean-up
- Define KPI baselines

**Phase 1 - Quick Wins (Month 2-5)**

- Near-expiry alerts
- Daily sales digest
- Freight invoice audit
- Supplier scorecard
- Label compliance check
- PO-to-invoice for modern trade
- Sales incentive engine

**Phase 2 - Core Operations (Month 5-12)**

- AI demand forecasting
- Depot auto-replenishment
- Route optimisation
- Distributor claims
- AP automation
- Suggested order
- Real-time OEE

**Phase 3 - Advanced AI (Month 12-24)**

- Predictive maintenance
- Vision inspection
- Trade promotion optimisation
- Image-recognition retail execution
- Production scheduling optimiser
- Distributor chatbot

## 7. Governance & Controls

- Automation Centre of Excellence: business owner + process lead + data engineer + ML engineer + RPA developer.
- Every automation has a named business owner and a KPI baseline before build.
- Human-in-the-loop for money movement, pricing, credit holds, hiring decisions and customer messages.
- Data privacy: consent for consumer/retailer data, role-based access, no personal data in prompts unless required.
- Model monitoring: accuracy drift alerts, monthly review, retraining schedule.
- Change management: train users, show 'why' behind recommendations, capture overrides.
- Security: secrets in a vault, least-privilege service accounts, audit logs on all bots.

## 8. Programme-Level Master Prompts

**Automation discovery workshop**

```text
You are an FMCG digital transformation consultant. For Acme Consumer Products (Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa), run an automation discovery: list the top 30 repetitive processes across all departments, estimate hours spent per month, error rate, and automation potential (RPA / AI / optimisation / IoT). Output a ranked table with value, feasibility, and suggested tool.
```

**Business case / ROI**

```text
You are an FMCG CFO advisor. Build a 3-year business case for the automation programme at Acme Consumer Products (Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa). Include investment (software, hardware, people), savings by use case, payback, NPV at 12%, risks and sensitivity. State every assumption.
```

**Board presentation**

```text
You are a strategy consultant. Write a 10-slide board presentation outline for Acme Consumer Products explaining the automation vision, roadmap, investment, expected KPIs and governance. One headline and 3 bullets per slide.
```

**Process documentation (SOP)**

```text
You are a process excellence lead. Write an SOP for the automated process '<PROCESS NAME>' at Acme Consumer Products: purpose, scope, roles (RACI), step-by-step flow, system steps vs. human steps, exceptions, controls, KPIs.
```

**Vendor / tool selection**

```text
You are an IT procurement advisor. Create an RFP evaluation matrix for selecting a <TOOL TYPE> for Acme Consumer Products (Company: Acme Consumer Products | Region: India | Categories: packaged foods, beverages, personal care, home care | Annual revenue: INR 500 Cr | ERP: SAP S/4HANA | Plants: 3 | Warehouses: 12 | Active SKUs: 650 | Distributors: 300 | Retail outlets: 80000 | Channels: General Trade, Modern Trade, E-commerce, Quick Commerce, HoReCa): functional, technical, commercial and support criteria with weights.
```

**Change management**

```text
You are an organisational change expert. Create a change management and training plan for field sales and plant teams at Acme Consumer Products adopting new automation tools; include communication calendar, champions network and adoption KPIs.
```
