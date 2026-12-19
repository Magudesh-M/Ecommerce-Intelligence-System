\# Business Requirements \& Analytical Guardrails



\## 1. Project \& Verified Baseline Scope



| Attribute          | Value                                     | Details                                                               |

| :---               | :---                                      | :---                                                                  |

| Project Name       | E-commerce BI \& Predictive Analytics      | End-to-end ETL, MySQL warehouse, EDA, ML, and Power BI reporting      |

| Data Source        | Brazilian E-Commerce Dataset by Olist     | 9 CSV tables · 1,550,922 raw rows · 52 columns                        |

| Observation Window | 2016-09-04 to 2018-10-17                  | 772 days (`2016-09` and `2018-10` are partial boundary months)        |

| Order Baseline     | 99,441 total orders                       | 96,478 delivered (97.02%) · 2,963 non-delivered/canceled (2.98%)      |

| Entity Baseline    | 96,096 unique buyers                      | 2,997 repeat buyers (3.12%) · 32,951 products · 3,095 sellers         |



\---



\## 2. Core Business Questions (`Q1`–`Q8`)



| ID     | Business Question                                             | Analytical / ML Method                                                           | Primary Deliverable                                                      |

| :---   | :---                                                          | :---                                                                             | :---                                                                     |

| \*\*Q1\*\* | Which products generate the highest revenue?                  | Product \& category revenue aggregation, Pareto (80/20) share, monthly trends     | Ranked top/bottom 10 product tables, category charts, SQL views          |

| \*\*Q2\*\* | Which customer segments generate the most revenue?            | RFM (Recency, Frequency, Monetary) scoring + K-Means clustering                  | Segment profile table, AOV \& frequency comparison, Power BI page         |

| \*\*Q3\*\* | Why are customers not returning to purchase again?            | Repeat-buyer rate, cohort retention matrix, delivery delay vs. review score tests| Cohort retention heatmap, statistical test summary, retention insights   |

| \*\*Q4\*\* | Which products will have high demand next month?              | Monthly SKU/category demand aggregation, seasonality check, time-series models   | Next-month demand forecast table for eligible high-volume products       |

| \*\*Q5\*\* | Which regions have declining sales?                           | State and city revenue aggregation, MoM/QoQ growth rates, regional comparison    | Declining-region table, state performance visuals, regional insights     |

| \*\*Q6\*\* | How much revenue might the company generate next month?       | Monthly revenue decomposition, baseline vs. ARIMA/ETS/regression backtesting     | Next-month revenue forecast, prediction intervals, MAE/RMSE/MAPE table   |

| \*\*Q7\*\* | Which customers are likely to stop purchasing?                | Explicit observation/target window split, behavioral features, classification    | Customer inactivity risk scores (High/Medium/Low) + ROC-AUC/PR-AUC       |

| \*\*Q8\*\* | Are there unusual sales patterns or suspicious transactions?  | IQR/Z-score rules + Isolation Forest multivariate outlier detection              | Flagged anomaly table, value/installment outlier summary, review rules   |



\---



\## 3. Mandatory Analytical Guardrails



| Guardrail                  | Applies To     | Rule \& Implementation                                                                                                  |

| :---                       | :---           | :---                                                                                                                   |

| Revenue vs. Profit         | Q1, Q2, Q5, Q6 | Olist contains no procurement cost (COGS) data; report gross item revenue (`price`) or order value (`price + freight`) |

| Partial Boundary Months    | Q1, Q5, Q6     | Handle `2016-09` and `2018-10` explicitly so incomplete months do not distort growth rates or time-series forecasts    |

| Correlation vs. Causation  | Q3             | Report links between delivery delays, review scores, and repeat buying as associations, not proven causal effects      |

| Strict Leakage Prevention  | Q6, Q7         | Use chronological train/test splits for forecasting and separate feature windows from target windows for risk scoring  |

| Inactivity Risk vs. Churn  | Q7             | Score low-frequency marketplace buyers on future purchase-inactivity risk rather than labeling them permanently churned|

| Anomalies vs. Fraud        | Q8             | Treat flagged outliers and reconciliation gaps as review candidates requiring investigation, not confirmed fraud       |

| Raw Data Preservation      | All            | Keep `data/raw/` CSVs strictly unmodified; write all cleaned outputs to `data/processed/`                              |

