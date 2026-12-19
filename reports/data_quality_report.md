# Olist E-Commerce Dataset — Data Quality Report

| Metric             | Value                                                          |
| :---               | :---                                                           |
| Project            | E-commerce Business Intelligence & Predictive Analytics System |
| Tables             | 9                                                              |
| Total Rows         | 1,550,922                                                      |
| Total Columns      | 52                                                             |
| Memory (RAM)       | 307.14 MB                                                      |
| Observation Window | 2016-09-04 21:15:19 to 2018-10-17 17:30:18                     |

---

## 1. Date & Timestamp Audit

### 1.1 Timestamp Parsing & Boundaries

| Table         | Column                        | Non-Null | Unparseable | Min Timestamp       | Max Timestamp       | Midnight % |
| :---          | :---                          | ---:     | ---:        | :---                | :---                | ---:       |
| orders        | order_purchase_timestamp      |   99,441 |           0 | 2016-09-04 21:15:19 | 2018-10-17 17:30:18 |      0.00% |
| orders        | order_approved_at             |   99,281 |           0 | 2016-09-15 12:16:38 | 2018-09-03 17:40:06 |      0.00% |
| orders        | order_delivered_carrier_date  |   97,658 |           0 | 2016-10-08 10:34:01 | 2018-09-11 19:48:28 |      0.00% |
| orders        | order_delivered_customer_date |   96,476 |           0 | 2016-10-11 13:46:32 | 2018-10-17 13:22:46 |      0.00% |
| orders        | order_estimated_delivery_date |   99,441 |           0 | 2016-09-30 00:00:00 | 2018-11-12 00:00:00 |    100.00% |
| order_items   | shipping_limit_date           |  112,650 |           0 | 2016-09-19 00:15:34 | 2020-04-09 22:35:08 |      0.00% |
| order_reviews | review_creation_date          |   99,224 |           0 | 2016-10-02 00:00:00 | 2018-08-31 00:00:00 |     99.91% |
| order_reviews | review_answer_timestamp       |   99,224 |           0 | 2016-10-07 18:32:28 | 2018-10-29 12:27:35 |      0.00% |

### 1.2 Chronological Sequence Inversions

| Rule                 | Compared | Violations | Pct    | Median Hrs | Worst Hrs |
| :---                 | ---:     | ---:       | ---:   | ---:       | ---:      |
| approved < purchase  |   99,281 |          0 | 0.000% |          — |         — |
| carrier < approved   |   97,644 |      1,359 | 1.392% |     -17.17 | -4,109.26 |
| carrier < purchase   |   97,658 |        166 | 0.170% |      -0.60 | -4,109.10 |
| delivered < carrier  |   96,475 |         23 | 0.024% |     -39.86 |   -386.31 |
| delivered < purchase |   96,476 |          0 | 0.000% |          — |         — |
| estimated < purchase |   99,441 |          0 | 0.000% |          — |         — |

### 1.3 Shipping Limit & Delivery Timing

| Metric                                    | Value         |
| :---                                      | ---:          |
| shipping_limit_date < purchase            |             0 |
| shipping_limit_date < approved            |           127 |
| shipping_limit_date > 60 days             |            12 |
| shipping_limit_date in 2019+              |             4 |
| Delivered Orders Analyzed                 |        96,470 |
| Delivery Lead Time — Median               |    10.22 days |
| Delivery Lead Time — Mean                 |    12.56 days |
| Delivery Lead Time — P95                  |    29.27 days |
| Delivery Lead Time — Max                  |   209.63 days |
| Late Deliveries (Strict Timestamp >)      | 7,826 (8.11%) |
| Late Deliveries (Calendar Date Only >)    | 6,534 (6.77%) |
| Same-Day Orders Flagged Late (00:00 Trap) |         1,292 |

---

## 2. Missing Values & Structural Gaps

### 2.1 Orders Missing Timestamps by Status

| Order Status | Total Orders | Appr Null | Appr %  | Carr Null | Carr %  | Deliv Null | Deliv % |
| :---         | ---:         | ---:      | ---:    | ---:      | ---:    | ---:       | ---:    |
| approved     |            2 |         0 |   0.00% |         2 | 100.00% |          2 | 100.00% |
| canceled     |          625 |       141 |  22.56% |       550 |  88.00% |        619 |  99.04% |
| created      |            5 |         5 | 100.00% |         5 | 100.00% |          5 | 100.00% |
| delivered    |       96,478 |        14 |   0.01% |         2 |   0.00% |          8 |   0.01% |
| invoiced     |          314 |         0 |   0.00% |       314 | 100.00% |        314 | 100.00% |
| processing   |          301 |         0 |   0.00% |       301 | 100.00% |        301 | 100.00% |
| shipped      |        1,107 |         0 |   0.00% |         0 |   0.00% |      1,107 | 100.00% |
| unavailable  |          609 |         0 |   0.00% |       609 | 100.00% |        609 | 100.00% |

### 2.2 Structural Gaps & Catalog Anomalies

| Finding                     | Summary                                                                                                                      |
| :---                        | :---                                                                                                                         |
| Delivered Anomalies         | 23 unique orders (approved: 2017-01=2, 2017-02=12; customer: 2017-05=1, 2017-11=1, 2018-06=3, 2018-07=3; both carr & cust=1) |
| Canceled with Delivery Date | 6 orders (5 in Oct 3–9, 2016; 1 in Feb 2018)                                                                                 |
| Products Co-Missing Blocks  | 610 metadata, 2 dimensions (overlap: 1 row → 611 affected products)                                                          |
| Unmapped Categories         | 13 products (24 order items; BRL 5,514.48 gross price)                                                                       |
| Raw Column Name Typos       | products.product_name_lenght, products.product_description_lenght                                                            |

---

## 3. Repeat Buyers & Location Consistency

| Metric                           | Count  | Note               |
| :---                             | ---:   | :---               |
| Unique Buyers                    | 96,096 | customer_unique_id |
| Repeat Buyers (2+ Orders)        |  2,997 | 3.12%              |
| Repeat-Buyer Orders              |  6,342 | —                  |
| Repeat Buyers with >1 ZIP Prefix |    250 | —                  |
| Repeat Buyers with >1 City       |    122 | —                  |
| Repeat Buyers with >1 State      |     39 | —                  |

---

## 4. Numeric Summary & Value Quality

### 4.1 Numeric Summary (16 Non-ZIP Columns)

| Table          | Column                     | Min       | P05    | Median   | Mean     | P95       | Max       | Std      |
| :---           | :---                       | ---:      | ---:   | ---:     | ---:     | ---:      | ---:      | ---:     |
| geolocation    | geolocation_lat            |  -36.6054 | -28.98 |   -22.92 |   -21.18 |     -7.67 |   45.0659 |     5.72 |
| geolocation    | geolocation_lng            | -101.4668 | -53.22 |   -46.64 |   -46.39 |    -38.50 |  121.1054 |     4.27 |
| order_items    | order_item_id              |      1.00 |   1.00 |     1.00 |     1.20 |      2.00 |     21.00 |     0.71 |
| order_items    | price                      |      0.85 |  17.00 |    74.99 |   120.65 |    349.90 |  6,735.00 |   183.63 |
| order_items    | freight_value              |      0.00 |   7.78 |    16.26 |    19.99 |     45.12 |    409.68 |    15.81 |
| order_payments | payment_sequential         |      1.00 |   1.00 |     1.00 |     1.09 |      1.00 |     29.00 |     0.71 |
| order_payments | payment_installments       |      0.00 |   1.00 |     1.00 |     2.85 |     10.00 |     24.00 |     2.69 |
| order_payments | payment_value              |      0.00 |  26.11 |   100.00 |   154.10 |    437.63 | 13,664.08 |   217.49 |
| order_reviews  | review_score               |      1.00 |   1.00 |     5.00 |     4.09 |      5.00 |      5.00 |     1.35 |
| products       | product_name_lenght        |      5.00 |  29.00 |    51.00 |    48.48 |     60.00 |     76.00 |    10.25 |
| products       | product_description_lenght |      4.00 | 150.00 |   595.00 |   771.50 |  2,063.00 |  3,992.00 |   635.12 |
| products       | product_photos_qty         |      1.00 |   1.00 |     1.00 |     2.19 |      6.00 |     20.00 |     1.74 |
| products       | product_weight_g           |      0.00 | 105.00 |   700.00 | 2,276.47 | 10,850.00 | 40,425.00 | 4,282.04 |
| products       | product_length_cm          |      7.00 |  16.00 |    25.00 |    30.82 |     65.00 |    105.00 |    16.91 |
| products       | product_height_cm          |      2.00 |   3.00 |    13.00 |    16.94 |     44.00 |    105.00 |    13.64 |
| products       | product_width_cm           |      6.00 |  11.00 |    20.00 |    23.20 |     47.00 |    118.00 |    12.08 |

### 4.2 Negative / Zero / Missing Check

| Table          | Column               | Negative | Zero | Missing |
| :---           | :---                 | ---:     | ---: | ---:    |
| order_items    | price                |        0 |    0 |       0 |
| order_items    | freight_value        |        0 |  383 |       0 |
| order_payments | payment_value        |        0 |    9 |       0 |
| order_payments | payment_installments |        0 |    2 |       0 |
| products       | product_weight_g     |        0 |    4 |       2 |
| products       | product_length_cm    |        0 |    0 |       2 |
| products       | product_height_cm    |        0 |    0 |       2 |
| products       | product_width_cm     |        0 |    0 |       2 |
| order_reviews  | review_score         |        0 |    0 |       0 |

---

## 5. Payments & Order-Level Financial Reconciliation

### 5.1 Payment Type Distribution

| Payment Type | Count  | Pct     |
| :---         | ---:   | ---:    |
| credit_card  | 76,795 | 73.922% |
| boleto       | 19,784 | 19.044% |
| voucher      |  5,775 |  5.559% |
| debit_card   |  1,529 |  1.472% |
| not_defined  |      3 |  0.003% |

### 5.2 Order-Level Reconciliation

| Metric                           | Value         |
| :---                             | ---:          |
| Comparable Orders (Both Present) |        98,665 |
| Orders Missing Items             |           775 |
| Orders Missing Payments          |             1 |
| Exact Match (0.00 BRL Diff)      |        98,089 |
| Rounding Diff (0.01–0.10 BRL)    |           317 |
| Larger Diff (> 0.10 BRL)         |           259 |
| Payment > Items + Freight        |           241 |
| Payment < Items + Freight        |            18 |
| Total Items + Freight (BRL)      | 15,843,409.78 |
| Total Payments (BRL)             | 15,846,280.17 |
| Net Diff: Payments - Items (BRL) |      2,870.39 |

---

## 6. Geolocation, Text Consistency & Reviews

### 6.1 Geolocation Audit

| Metric                       | Value          |
| :---                         | ---:           |
| Raw Rows                     |      1,000,163 |
| Exact-Deduplicated Rows      |        738,332 |
| Exact Duplicate Rows Dropped |        261,831 |
| Unique ZIP Prefixes          |         19,015 |
| Out-of-Brazil Points         |    31 (0.0031%)|
| ZIP Prefixes Affected        |             20 |

### 6.2 City & State Text Consistency

| Table       | Raw Cities | Norm Cities | Collapsed | Non-ASCII | Has Upper | Bad WS | Other Chars | Bad States |
| :---        | ---:       | ---:        | ---:      | ---:      | ---:      | ---:   | ---:        | ---:       |
| customers   |      4,119 |       4,119 |         0 |         0 |         0 |      0 |           1 |          0 |
| sellers     |        611 |         606 |         5 |         2 |         0 |      3 |          21 |          0 |
| geolocation |      8,011 |       5,965 |     2,046 |     2,085 |         0 |      6 |          26 |          0 |

### 6.3 Reviews Integrity Summary

| Metric                           | Count | Note                                |
| :---                             | ---:  | :---                                |
| Extra Duplicate review_id Rows   |   814 | Across 789 IDs (0 score conflicts)  |
| Extra Duplicate order_id Rows    |   551 | Across 547 orders                   |
| answer_timestamp < creation_date |     0 | No inversions                       |

### 6.4 Review Score Distribution

| Review Score | Count  | Pct    |
| :---         | ---:   | ---:   |
|            1 | 11,424 | 11.51% |
|            2 |  3,151 |  3.18% |
|            3 |  8,179 |  8.24% |
|            4 | 19,142 | 19.29% |
|            5 | 57,328 | 57.78% |

---

## 7. Statistical Outliers (Tukey 1.5×IQR)

| Table          | Column            | Q1     | Q3       | Lower     | Upper    | Max       | Outliers | Pct    |
| :---           | :---              | ---:   | ---:     | ---:      | ---:     | ---:      | ---:     | ---:   |
| order_items    | price             |  39.90 |   134.90 |   -102.60 |   277.40 |  6,735.00 |    8,427 |  7.48% |
| order_items    | freight_value     |  13.08 |    21.15 |      0.98 |    33.25 |    409.68 |   12,134 | 10.77% |
| order_payments | payment_value     |  56.79 |   171.84 |   -115.78 |   344.41 | 13,664.08 |    7,981 |  7.68% |
| products       | product_weight_g  | 300.00 | 1,900.00 | -2,100.00 | 4,300.00 | 40,425.00 |    4,551 | 13.81% |
| products       | product_length_cm |  18.00 |    38.00 |    -12.00 |    68.00 |    105.00 |    1,380 |  4.19% |
| products       | product_height_cm |   8.00 |    21.00 |    -11.50 |    40.50 |    105.00 |    1,892 |  5.74% |
| products       | product_width_cm  |  15.00 |    30.00 |     -7.50 |    52.50 |    118.00 |      912 |  2.77% |

---

## 8. ETL Action Matrix & Analytical Guardrails

| Table          | Issue                   | Planned ETL Rule (03_data_cleaning.ipynb)                                                                    |
| :---           | :---                    | :---                                                                                                         |
| orders         | Timestamps & lateness   | Cast 5 cols to datetime; flag 1,359/166/23 inversions; compute late flag via calendar date (1,292 trap)      |
| orders         | Edge-case statuses      | Retain 23 delivered anomalies flagged; exclude canceled (incl. 6 w/ delivery date) from realized revenue KPIs |
| order_items    | Shipping limit outliers | Cast to datetime; flag 4 rows in 2019+ (3 orders) & 12 rows >60 days without deleting revenue                |
| order_payments | Zero & not_defined rows | Impute 2 zero-installment credit_card rows to 1 w/ flag; keep zero-voucher & not_defined flagged             |
| order_payments | Item reconciliation     | Use price for product revenue & price+freight for order value; flag 259 mismatches >0.10 BRL for review      |
| products       | Metadata, typos & nulls | Rename *_lenght -> *_length; fill 610 nulls as 'uncategorized'; map 2 orphan cats via LEFT JOIN              |
| products       | Dimensions & zero weight| Treat 4 zero-weight rows as missing; impute via category median (global fallback for 1 null-cat row) w/ flag |
| order_reviews  | IDs & missing comments  | Keep PK (review_id, order_id); summarize per order_id on order joins; fill blank text w/ flag                |
| geolocation    | Dedup & Brazil bounds   | Drop 261,831 exact dupes & 31 out-of-bounds points; collapse to 1 median lat/lng row per ZIP                 |
| All locations  | ZIPs & city strings     | Zero-pad ZIP prefixes to 5-char strings; apply NFKD ASCII/lowercase/whitespace normalization                 |
| All numeric    | IQR statistical outliers| Retain all legitimate upper-tail rows; flag extreme values for anomaly review (not confirmed fraud)          |

> **Notes:** Olist contains no procurement cost (COGS) data, so financial reporting tracks gross revenue rather than profit. Statistical outliers and mismatches represent review candidates, not confirmed fraud. Raw CSVs remain strictly unmodified.

---

## 9. Appendix: Full-File Schema & Cardinality (52 Columns)

| Table                | Column                        | Dtype   | Non-Null  | Unique  |
| :---                 | :---                          | :---    | ---:      | ---:    |
| customers            | customer_id                   | object  |    99,441 |  99,441 |
| customers            | customer_unique_id            | object  |    99,441 |  96,096 |
| customers            | customer_zip_code_prefix      | int64   |    99,441 |  14,994 |
| customers            | customer_city                 | object  |    99,441 |   4,119 |
| customers            | customer_state                | object  |    99,441 |      27 |
| geolocation          | geolocation_zip_code_prefix   | int64   | 1,000,163 |  19,015 |
| geolocation          | geolocation_lat               | float64 | 1,000,163 | 717,360 |
| geolocation          | geolocation_lng               | float64 | 1,000,163 | 717,613 |
| geolocation          | geolocation_city              | object  | 1,000,163 |   8,011 |
| geolocation          | geolocation_state             | object  | 1,000,163 |      27 |
| order_items          | order_id                      | object  |   112,650 |  98,666 |
| order_items          | order_item_id                 | int64   |   112,650 |      21 |
| order_items          | product_id                    | object  |   112,650 |  32,951 |
| order_items          | seller_id                     | object  |   112,650 |   3,095 |
| order_items          | shipping_limit_date           | object  |   112,650 |  93,318 |
| order_items          | price                         | float64 |   112,650 |   5,968 |
| order_items          | freight_value                 | float64 |   112,650 |   6,999 |
| order_payments       | order_id                      | object  |   103,886 |  99,440 |
| order_payments       | payment_sequential            | int64   |   103,886 |      29 |
| order_payments       | payment_type                  | object  |   103,886 |       5 |
| order_payments       | payment_installments          | int64   |   103,886 |      24 |
| order_payments       | payment_value                 | float64 |   103,886 |  29,077 |
| order_reviews        | review_id                     | object  |    99,224 |  98,410 |
| order_reviews        | order_id                      | object  |    99,224 |  98,673 |
| order_reviews        | review_score                  | int64   |    99,224 |       5 |
| order_reviews        | review_comment_title          | object  |    11,568 |   4,527 |
| order_reviews        | review_comment_message        | object  |    40,977 |  36,159 |
| order_reviews        | review_creation_date          | object  |    99,224 |     636 |
| order_reviews        | review_answer_timestamp       | object  |    99,224 |  98,248 |
| orders               | order_id                      | object  |    99,441 |  99,441 |
| orders               | customer_id                   | object  |    99,441 |  99,441 |
| orders               | order_status                  | object  |    99,441 |       8 |
| orders               | order_purchase_timestamp      | object  |    99,441 |  98,875 |
| orders               | order_approved_at             | object  |    99,281 |  90,733 |
| orders               | order_delivered_carrier_date  | object  |    97,658 |  81,018 |
| orders               | order_delivered_customer_date | object  |    96,476 |  95,664 |
| orders               | order_estimated_delivery_date | object  |    99,441 |     459 |
| products             | product_id                    | object  |    32,951 |  32,951 |
| products             | product_category_name         | object  |    32,341 |      73 |
| products             | product_name_lenght           | float64 |    32,341 |      66 |
| products             | product_description_lenght    | float64 |    32,341 |   2,960 |
| products             | product_photos_qty            | float64 |    32,341 |      19 |
| products             | product_weight_g              | float64 |    32,949 |   2,204 |
| products             | product_length_cm             | float64 |    32,949 |      99 |
| products             | product_height_cm             | float64 |    32,949 |     102 |
| products             | product_width_cm              | float64 |    32,949 |      95 |
| sellers              | seller_id                     | object  |     3,095 |   3,095 |
| sellers              | seller_zip_code_prefix        | int64   |     3,095 |   2,246 |
| sellers              | seller_city                   | object  |     3,095 |     611 |
| sellers              | seller_state                  | object  |     3,095 |      23 |
| category_translation | product_category_name         | object  |        71 |      71 |
| category_translation | product_category_name_english | object  |        71 |      71 |