# Dataset Documentation

## 1. Data Source & Storage Policy

| Field          | Details                                                     |
| :---           | :---                                                        |
| Dataset        | Brazilian E-Commerce Public Dataset by Olist (Kaggle)       |
| Source URL     | https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce |
| Time Span      | 2016-09-04 21:15:19 to 2018-10-17 17:30:18 (772 days)       |
| Storage Policy | Raw, processed, and feature CSVs stay local (gitignored)    |
| Git Exception  | Only this `data/README.md` is tracked via `!data/README.md` |

---

## 2. Folder Structure

| Folder            | Purpose                                                              |
| :---              | :---                                                                 |
| `data/raw/`       | Original Olist CSV files (strictly read-only; never edit in place)   |
| `data/processed/` | Cleaned and standardized tables exported by the Day 2 ETL pipeline   |
| `data/features/`  | Engineered analytical and ML feature tables (RFM, risk, forecasting) |

---

## 3. Verified Raw File Inventory (`data/raw/`)

| #  | File Name                               |      Rows | Cols | File Size (MiB) | RAM (MB) | Primary Key (PK)                 |
| :- | :---                                    |      ---: | ---: |            ---: |     ---: | :---                             |
| 1  | `olist_customers_dataset.csv`           |    99,441 |    5 |            8.62 |    26.59 | `customer_id`                    |
| 2  | `olist_geolocation_dataset.csv`         | 1,000,163 |    5 |           58.44 |   129.38 | None (19,015 unique ZIPs)        |
| 3  | `olist_order_items_dataset.csv`         |   112,650 |    7 |           14.72 |    35.99 | `(order_id, order_item_id)`      |
| 4  | `olist_order_payments_dataset.csv`      |   103,886 |    5 |            5.51 |    16.23 | `(order_id, payment_sequential)` |
| 5  | `olist_order_reviews_dataset.csv`       |    99,224 |    7 |           13.78 |    39.12 | `(review_id, order_id)`          |
| 6  | `olist_orders_dataset.csv`              |    99,441 |    8 |           16.84 |    52.94 | `order_id`                       |
| 7  | `olist_products_dataset.csv`            |    32,951 |    9 |            2.27 |     6.30 | `product_id`                     |
| 8  | `olist_sellers_dataset.csv`             |     3,095 |    4 |            0.17 |     0.59 | `seller_id`                      |
| 9  | `product_category_name_translation.csv` |        71 |    2 |            0.00 |     0.01 | `product_category_name`          |

### Summary Metrics

| Summary Metric  | Value                                                                |
| :---            | :---                                                                 |
| Total Files     | 9 CSV files (`archive.zip` deleted after extraction)                 |
| Total Records   | 1,550,922 rows                                                       |
| Total Columns   | 52 columns                                                           |
| Total Footprint | ~120.34 MiB on disk (~126.2 MB decimal) · 307.14 MB exact Pandas RAM |

---

## 4. Key Raw Data Notes

| Table           | Observation                                                                          |
| :---            | :---                                                                                 |
| `customers`     | `customer_id` is 1:1 per order; `customer_unique_id` tracks `96,096` unique buyers   |
| `geolocation`   | Contains `261,831` exact duplicate rows and `31` points outside Brazil bounds        |
| `orders`        | `96,478` delivered (`97.02%`); `2016-09` and `2018-10` are partial boundary months   |
| `order_items`   | `775` orders in `orders` have no item rows; `4` shipping limits sit in `2019+`       |
| `products`      | `610` null-metadata rows, `2` null-dimension rows (`1` overlap), `13` unmapped cats  |
| `order_reviews` | `768` orders have no review; `814` extra `review_id` and `551` extra `order_id` rows |