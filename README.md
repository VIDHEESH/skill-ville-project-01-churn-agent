# Skill Ville – Project 1: AuraRetail Churn & Revenue Modeling (Gemini Data Science Agent)

Completed as part of **Google Code Vipassana Season 17 (Skill Ville)** on Google Cloud.

This project demonstrates an end-to-end, multi-engine data science workflow on Google Cloud using the **Gemini Data Science Agent** inside **BigQuery Studio**—covering data auditing, BigQuery DataFrames (`BigFrames`), BigQuery ML (`BOOSTED_TREE_CLASSIFIER` + `ARIMA_PLUS`), and serverless Apache Spark (`PySpark`).

---

## Architecture & What I Built

- **Environment & Data Pipeline:** Enabled BigQuery, Colab Enterprise, Dataform, and Dataproc APIs (`infra/01_enable_apis_and_iam.sh`) and loaded the deterministic AuraRetail synthetic dataset (`customers`, `orders`, `support_tickets`, `web_events`) plus analytics views (`v_customer_churn_features`, `v_daily_region_revenue`) into BigQuery (`gdp-event-vprzfu.auraretail_ds`).
- **Metadata & Semantic Audit:** Audited BigQuery schemas to flag columns missing semantic descriptions (`chnl_src_id`, `cust_tier_cd`, `net_amount_usd`, `rev_adj_flg`).
- **Python / Pandas EDA & Campaign Join:** Joined `sample_marketing_campaigns.csv` with `@customers` and `@orders` using the Gemini Data Science Agent.
- **BigQuery DataFrames (`BigFrames 2.0`):** Built a zero-copy feature engineering and `XGBClassifier` pipeline compiled to BigQuery SQL.
- **BigQuery ML:** Trained a `BOOSTED_TREE_CLASSIFIER` churn model (`churn_boosted_tree_v1`) with global and per-customer explanations (`ENABLE_GLOBAL_EXPLAIN = TRUE`), plus a 30-day regional net revenue forecast using `ARIMA_PLUS`.
- **Managed Service for Apache Spark:** Ran serverless customer segmentation via Dataproc Spark Connect (`PySpark`).

---

## Key Results & Metrics

### 1. Model Evaluation Comparison
| Model / Engine | Precision | Recall | Accuracy | F1 Score | Log Loss | ROC AUC |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **BigQuery DataFrames 2.0 (`XGBClassifier`)** | 0.857 | 0.600 | 0.900 | 0.706 | 0.287 | **0.917** |
| **BigQuery ML (`churn_boosted_tree_v1`)** | 0.591 | 0.756 | 0.846 | 0.664 | 0.420 | **0.884** |

### 2. Top Global Churn Drivers (BigQuery ML)
The top features driving customer churn (ranked by Mean Absolute Attribution) are:
1. `recency_days` *(strongest driver)*
2. `escalated_tickets`
3. `return_rate`
4. `web_events_90d`
5. `net_lifetime_spend_usd`

### 3. Customer Segmentation (Dataproc Serverless Spark)
| Segment ID | Customers | Avg LTV (USD) | Avg Recency (Days) | Avg Return % | Churn Rate % |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **0** | 2,991 | $565.01 | 109.1 | 4.6% | 16.4% |
| **1** | 498 | $591.56 | 135.6 | 7.2% | **54.6%** |
| **2** | 404 | $192.76 | 138.3 | **67.9%** | 43.8% |
| **3** | 1,107 | **$2,943.36** | **21.0** | 8.3% | **2.2%** |

---

## Screenshots

### BigQuery DataFrames 2.0 XGBClassifier Evaluation
![BigFrames XGBClassifier Evaluation](screenshots/BigQuery%20DataFrames%202.0%20XGBClassifier%20Evaluation.png)

### BigQuery ML Global Feature Attributions (Top 10 Churn Drivers)
![BQML Global Feature Attributions](screenshots/BigQuery%20ML%20Global%20Feature%20Attributions%20(Top%2010%20Churn%20Drivers).png)
![BQML Global Feature Attributions Full](screenshots/BigQuery%20ML%20Global%20Feature%20Attributions%20(Top%2010%20Churn%20Drivers)1.png)

### Per-Customer Explainable AI Predictions
![Per-customer Explainable AI](screenshots/Per-customer%20Explainable%20AI.png)

### 30-Day Regional Net Revenue Forecast (BigQuery ML ARIMA_PLUS, 95% CI)
![30-Day Revenue Forecast](screenshots/30-Day%20Regional%20Net%20Revenue%20Forecast%20(BigQuery%20ML%20ARIMA_PLUS%2C%2095%25%20CI).png)
![30-Day Revenue Forecast Dates](screenshots/30-Day%20Regional%20Net%20Revenue%20Forecast%20(BigQuery%20ML%20ARIMA_PLUS%2C%2095%25%20CI)1.png)

### Dataproc Spark Session & Customer Segmentation
![Dataproc Spark Session](screenshots/Dataproc%20Spark%20Session.png)
![Dataproc Spark Session Output](screenshots/Dataproc%20Spark%20Session1.png)

### Metadata Audit SQL Output
![Metadata Audit SQL](screenshots/metadata_audit_sql.png)

---

## Fixes Applied While Running
- Added the `user:` prefix to `PRINCIPAL_EMAIL` in `.env` (`user:vidheesh1@gmail.com`) so `gcloud` IAM bindings succeeded.
- Replaced `AS rows` with `AS row_count` in `infra/02_load_bigquery_dataset.sh` verification query to avoid the BigQuery reserved keyword syntax error.
- Removed `auto_class_weights` from `bigframes.ml.ensemble.XGBClassifier` (BigFrames 2.0 compatibility) and switched to `bpd.options.compute.allow_large_results`.
- Authorized Dataproc Serverless End User Credentials (EUC) via OAuth before launching the Spark Connect session.

## Files Included
- `01_day_in_the_life_dsa_walkthrough.ipynb` — Executed notebook with outputs.
- `SKILL.md` — Reusable Agent Skill definition.
- `screenshots/` — Execution outputs, evaluation metrics, and forecast charts.
