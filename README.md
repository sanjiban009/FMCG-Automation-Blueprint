# FMCG Automation Blueprint

Seven FP&A and Commercial MI reports for an FMCG company, automated end to end in one Python notebook. One run builds the weekly sales pack, the budget-vs-actual bridge, demand forecasts, replenishment flags, promotion ROI, anomaly alerts, an Excel MI pack and a ready-to-paste AI commentary prompt pack.

![YTD net sales bridge: budget to actual](sample_output/bva_bridge.png)

> All data is synthetic, for a fictional company, **Bharat Consumer Goods Ltd** (India, 24 SKUs, 4 categories, 4 regions, 102 weeks from Jan 2025 to Dec 2026).

## What it automates

| # | Automation | Replaces | Owner | Frequency |
|---|---|---|---|---|
| 1 | Weekly Sales MI pack (KPIs, YoY, category × region) | Manual Excel pivots | Commercial MI | Weekly, Monday 8am |
| 2 | Budget vs Actual with Price / Volume / Mix bridge | Month-end variance workings | FP&A | Monthly (WD+3) |
| 3 | SKU demand forecast + accuracy tracking (MAPE, bias) | Gut-feel S&OP numbers | Demand Planning | Weekly |
| 4 | Inventory replenishment: safety stock, reorder point, weeks of cover | Planner spreadsheets | Supply Chain | Daily / weekly |
| 5 | Trade promotion ROI (uplift vs baseline) | Post-event decks | Trade Marketing / RGM | Per promo |
| 6 | Anomaly alerts (volume spikes, drops, margin leaks) | Someone noticing late | MI + Sales Ops | Daily |
| 7 | Excel MI pack export + AI commentary prompts | Writing commentary by hand | FP&A / MI | With every refresh |

## Results from the sample run

- **YTD net sales:** Rs 163.6 Cr budget → Rs 161.7 Cr actual. Volume −3.0, Mix −0.9, Price +1.8 (Rs Cr).
- **Forecast accuracy:** portfolio MAPE about 10.8% on an 8-week backtest, no SKU above 20%.
- **Replenishment:** 19 SKUs OK, 5 flagged as stock-out risk.
- **Outputs:** Excel MI pack (9 sheets), 2 charts, prompt pack, automation roadmap.

![Weekly net sales by category and YTD by region](sample_output/sales_mi.png)

## Walkthrough video

A 6-minute narrated walkthrough is in [`media/FMCG_Automation_Walkthrough.mp4`](media/FMCG_Automation_Walkthrough.mp4) (voiceover made with ElevenLabs).

## Repository layout

```
FMCG_Automation_Blueprint.ipynb   main notebook: data, 7 automations, exports
Open_Excel_Pack.ipynb             opens every sheet of the Excel MI pack
sample_output/                    files produced by one run of the notebook
blueprint_generator/              fmcg_automation.py: company-wide automation
                                  plan (14 departments, 37 use cases) + AI prompts
media/                            walkthrough video
requirements.txt
```

## Run it

```bash
pip install -r requirements.txt
jupyter notebook FMCG_Automation_Blueprint.ipynb
```

Then **Kernel → Restart & Run All**. Outputs are written to `fmcg_automation_output/` next to the notebook.

### Company-wide automation plan

`blueprint_generator/fmcg_automation.py` uses only the Python standard library. It writes a full automation blueprint (Markdown), a JSON prompt library and a prioritised CSV backlog, tailored to your company profile:

```bash
python3 blueprint_generator/fmcg_automation.py --company "Your Company" --region "India" --distributors 450 --outlets 120000
python3 blueprint_generator/fmcg_automation.py --list
```

## Use with real data

Replace Section 1 of the notebook with your own extract (`pd.read_sql`, SAP export, `pd.read_excel`) and keep these column names: `week, sku_id, sku_name, category, region, units, gross_sales, net_sales, cogs, promo_flag, discount_pct`. Everything downstream works unchanged.

## Put it on autopilot

1. Run headless with [papermill](https://papermill.readthedocs.io): `papermill FMCG_Automation_Blueprint.ipynb runs/out_$(date +%F).ipynb`
2. Schedule it with cron or Windows Task Scheduler, for example `0 8 * * 1` for every Monday at 8am.
3. Email the Excel pack, or post alerts to Teams through an incoming webhook.
4. Keep a human sign-off before AI commentary reaches leadership.

## Roadmap

Next: distributor claims validation, primary vs secondary reconciliation, rolling 12–18 month forecast, working capital / DSO tracker. Later: cost-to-serve by channel, price-pack architecture. Full list in [`sample_output/automation_roadmap.csv`](sample_output/automation_roadmap.csv).

## Author

**Sanjiban Das** · Finance and commercial analytics, Kolkata
[Portfolio](https://claude.ai/artifact/LUe5jYquuTGoMS2ecHkqF6) · [LinkedIn](https://www.linkedin.com/in/sanjibandas009/)
