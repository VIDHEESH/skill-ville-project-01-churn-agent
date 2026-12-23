# Skill Ville – Project 1: AuraRetail Churn & Revenue Modeling (Gemini Data Science Agent)

Completed as part of **Google Code Vipassana Season 17 (Skill Ville)** on Google Cloud.

## What I Built & Executed
- **Environment & Data Pipeline:** Enabled BigQuery, Colab Enterprise, Dataform, and Dataproc APIs (`infra/01_enable_apis_and_iam.sh`) and loaded the deterministic AuraRetail synthetic dataset (`customers`, `orders`, `support_tickets`, `web_events`) plus analytics views (`v_customer_churn_features`, `v_daily_region_revenue`) into BigQuery (`gdp-event-vprzfu.auraretail_ds`).
- **Python / Pandas EDA & Campaign Join:** Joined `sample_marketing_campaigns.csv` with `@customers` and `@orders` using the Gemini Data Science Agent.
- **BigQuery DataFrames (BigFrames 2.0):** Built a zero-copy feature engineering and `XGBClassifier` pipeline compiled to BigQuery SQL.
- **BigQuery ML:** Trained a `BOOSTED_TREE_CLASSIFIER` churn model with global explanations (`ENABLE_GLOBAL_EXPLAIN = TRUE`) and a 30-day `ARIMA_PLUS` revenue forecast.
- **Managed Service for Apache Spark:** Ran serverless PCA + KMeans customer segmentation via Spark Connect.

## Fixes Applied While Running
- Replaced `AS rows` with `AS row_count` in `infra/02_load_bigquery_dataset.sh` verification query to avoid the BigQuery reserved keyword error.
- Removed `auto_class_weights` from `bigframes.ml.ensemble.XGBClassifier` (BigFrames 2.0 compatibility) and updated `allow_large_results` option path.
- Authorized Dataproc Serverless End User Credentials (EUC) for Spark Connect.

## Files Included
- `01_day_in_the_life_dsa_walkthrough.ipynb` — Executed notebook with outputs.
