# Olist E-Commerce Dataset — Data Dictionary

## 1. Project Information

| Attribute          | Details                                                        |
| :---               | :---                                                           |
| Project            | E-commerce Business Intelligence & Predictive Analytics System |
| Source             | Brazilian E-Commerce Public Dataset by Olist (Kaggle)          |
| Observation Window | 2016-09-04 21:15:19 to 2018-10-17 17:30:18 (772 days)          |
| Total Datasets     | 9 CSV tables · 1,550,922 rows · 52 columns                     |
| Storage & Memory   | ~120.34 MiB on disk · 307.14 MB exact Pandas RAM               |

---

## 2. Dataset Overview

| #  | Dataset              | File Name                             | Records   | Cols | Primary Key                    | Purpose                                |
| :- | :---                 | :---                                  | ---:      | ---: | :---                           | :---                                   |
| 1  | Customers            | olist_customers_dataset.csv           |    99,441 |    5 | customer_id                    | Customer IDs and location profiles     |
| 2  | Geolocation          | olist_geolocation_dataset.csv         | 1,000,163 |    5 | None (19,015 unique ZIPs)      | ZIP-code prefix lat/lng coordinates    |
| 3  | Orders               | olist_orders_dataset.csv              |    99,441 |    8 | order_id                       | Order status and 5 timestamps          |
| 4  | Order Items          | olist_order_items_dataset.csv         |   112,650 |    7 | (order_id, order_item_id)      | Items, sellers, prices, and freight    |
| 5  | Payments             | olist_order_payments_dataset.csv      |   103,886 |    5 | (order_id, payment_sequential) | Payment methods, installments, values  |
| 6  | Reviews              | olist_order_reviews_dataset.csv       |    99,224 |    7 | (review_id, order_id)          | Star ratings and optional comments     |
| 7  | Products             | olist_products_dataset.csv            |    32,951 |    9 | product_id                     | Categories, text stats, and dimensions |
| 8  | Sellers              | olist_sellers_dataset.csv             |     3,095 |    4 | seller_id                      | Merchant IDs and location profiles     |
| 9  | Category Translation | product_category_name_translation.csv |        71 |    2 | product_category_name          | Portuguese-to-English category mapping |

---

## 3. Dataset Descriptions

| Section | Dataset              | Business Description                                                           |
| :---    | :---                 | :---                                                                           |
| 3.1     | Customers            | Per-order customer IDs, persistent unique buyer IDs, and location details.     |
| 3.2     | Geolocation          | Latitude and longitude coordinates mapped to 5-digit Brazilian ZIP prefixes.   |
| 3.3     | Orders               | Order lifecycle status and five timestamps from checkout through delivery.     |
| 3.4     | Order Items          | Purchased products, assigned sellers, prices, freight, and shipping deadlines. |
| 3.5     | Payments             | Checkout payment methods, installment counts, and transaction payment values.  |
| 3.6     | Reviews              | Post-purchase 1-5 star ratings, optional text comments, and survey timestamps. |
| 3.7     | Products             | Product categories, title/description lengths, photo counts, and dimensions.   |
| 3.8     | Sellers              | Marketplace merchant identifiers and seller city/state locations.              |
| 3.9     | Category Translation | Lookup table translating Portuguese category names into English.               |

---

## 4. Data Dictionary Details

### 4.1 Customers (olist_customers_dataset.csv)

#### Columns

| Column Name              | Data Type    | Description                                          | Business Purpose                             |
| :---                     | :---         | :---                                                 | :---                                         |
| customer_id              | VARCHAR(32)  | Unique identifier assigned to a customer per order   | Connects customer records with orders        |
| customer_unique_id       | VARCHAR(32)  | Persistent ID representing the real unique buyer     | Tracks repeat buyers (96,096 unique)         |
| customer_zip_code_prefix | VARCHAR(5)   | First five digits of customer ZIP code (raw int64)   | Supports geographic mapping and ZIP joins    |
| customer_city            | VARCHAR(100) | City where the customer is located (4,119 unique)    | Supports city-level sales analysis           |
| customer_state           | CHAR(2)      | Two-letter Brazilian state code (27 unique)          | Supports state-level regional sales analysis |

#### Keys, Relationships & Business Applications

| Aspect                | Details                                                                                   |
| :---                  | :---                                                                                      |
| Primary Key           | customer_id (99,441 rows; 1 row per order; 0 nulls)                                       |
| Order Relationship    | customer_id links Customers to Orders (1:1 per order, 0 orphans)                          |
| Repeat Buyer Pattern  | 2,997 repeat buyers (3.12%); 3,345 extra rows; max 17 orders per buyer                    |
| Address Shifts        | Repeat buyers with >1 ZIP: 250 · >1 city: 122 · >1 state: 39                              |
| Location Join         | customer_zip_code_prefix -> geolocation (278 rows / 157 unique ZIPs unmapped)             |
| Data Quality Note     | Zero-pad ZIP prefixes to 5 chars; 1 city has unexpected non-letter characters             |
| Business Applications | 1. Retention rates · 2. State/city demand · 3. RFM segmentation · 4. Inactivity modeling  |

---

### 4.2 Geolocation (olist_geolocation_dataset.csv)

#### Columns

| Column Name                 | Data Type     | Description                                       | Business Purpose                           |
| :---                        | :---          | :---                                              | :---                                       |
| geolocation_zip_code_prefix | VARCHAR(5)    | First five digits of Brazilian ZIP (raw int64)    | Join key for customer and seller locations |
| geolocation_lat             | DECIMAL(10,6) | Latitude coordinate of ZIP-code area              | Supports maps and distance calculations    |
| geolocation_lng             | DECIMAL(10,6) | Longitude coordinate of ZIP-code area             | Supports maps and distance calculations    |
| geolocation_city            | VARCHAR(100)  | City name for the ZIP prefix (8,011 raw unique)   | Standardizes city-level geographic labels  |
| geolocation_state           | CHAR(2)       | Two-letter Brazilian state code (27 unique)       | Supports state-level geographic validation |

#### Keys, Relationships & Business Applications

| Aspect                | Details                                                                                   |
| :---                  | :---                                                                                      |
| Primary Key           | None in raw CSV (1,000,163 rows; 19,015 unique ZIP prefixes; max 1,146 rows/ZIP)          |
| Relationships         | Lookup table for customers and sellers after collapsing to 1 median row per ZIP           |
| Duplicates & Bounds   | 261,831 exact dupes (738,332 deduped); 31 points (20 ZIPs) outside Brazil bounds          |
| Text Consistency      | NFKD normalization collapses 2,046 city variants (8,011 -> 5,965; 2,085 non-ASCII)        |
| Data Quality Note     | Drop exact dupes and out-of-Brazil points before median lat/lng; zero-pad ZIP to 5 chars  |
| Business Applications | 1. Demand/supply maps · 2. Shipping distances · 3. Regional delivery bottleneck checks    |

---

### 4.3 Orders (olist_orders_dataset.csv)

#### Columns

| Column Name                   | Data Type   | Description                                       | Business Purpose                              |
| :---                          | :---        | :---                                              | :---                                          |
| order_id                      | VARCHAR(32) | Unique identifier for each customer order         | Anchors all item, payment, and review records |
| customer_id                   | VARCHAR(32) | Foreign key linking to Customers table            | Connects order to buyer ID and location       |
| order_status                  | VARCHAR(20) | Lifecycle state (delivered, shipped, canceled...) | Filters completed sales (96,478 / 97.02%)     |
| order_purchase_timestamp      | DATETIME    | Date and time when customer placed order          | Drives sales trends, cohorts, and forecasting |
| order_approved_at             | DATETIME    | Payment approval timestamp (160 nulls / 0.16%)    | Measures payment processing latency           |
| order_delivered_carrier_date  | DATETIME    | Carrier handoff timestamp (1,783 nulls / 1.79%)   | Tracks seller fulfillment and dispatch speed  |
| order_delivered_customer_date | DATETIME    | Customer delivery timestamp (2,965 nulls / 2.98%) | Measures lead time and late deliveries        |
| order_estimated_delivery_date | DATETIME    | Promised delivery date at checkout (100% 00:00)   | Benchmarks promised vs. actual delivery       |

#### Keys, Relationships & Business Applications

| Aspect                | Details                                                                                   |
| :---                  | :---                                                                                      |
| Primary Key           | order_id (99,441 rows; 1 row per order; 0 nulls)                                          |
| Relationships         | customer_id -> customers (0 orphans); missing child rows: 775 items, 1 pay, 768 reviews   |
| Edge-Case Statuses    | 23 delivered rows missing >=1 timestamp (14 appr, 2 carr, 8 cust, 1 both); 6 canc deliv   |
| Sequence Inversions   | carrier < approved: 1,359 · carrier < purchase: 166 · delivered < carrier: 23             |
| Midnight Lateness     | Strict > flags 7,826 (8.11%) vs. calendar date > 6,534 (6.77%); 1,292 false-late trap     |
| Data Quality Note     | Cast 5 strings to DATETIME; flag inversions; evaluate lateness at calendar-date level     |
| Business Applications | 1. Revenue trends · 2. Cancellation rates · 3. Delay vs. retention · 4. ML recency        |

---

### 4.4 Order Items (olist_order_items_dataset.csv)

#### Columns

| Column Name         | Data Type     | Description                                       | Business Purpose                             |
| :---                | :---          | :---                                              | :---                                         |
| order_id            | VARCHAR(32)   | Foreign key linking to Orders table               | Groups line items inside each order          |
| order_item_id       | INT           | Sequential item number (1 to 21) within an order  | Distinguishes items in multi-item baskets    |
| product_id          | VARCHAR(32)   | Foreign key linking to Products table             | Tracks revenue and units per product         |
| seller_id           | VARCHAR(32)   | Foreign key linking to Sellers table              | Evaluates seller volume and SLA performance  |
| shipping_limit_date | DATETIME      | Seller deadline to hand parcel to carrier         | Monitors seller dispatch SLA compliance      |
| price               | DECIMAL(10,2) | Individual item selling price in BRL (0.85-6,735) | Core gross product and category revenue      |
| freight_value       | DECIMAL(10,2) | Individual item shipping fee in BRL (0-409.68)    | Tracks shipping costs and gross order value  |

#### Keys, Relationships & Business Applications

| Aspect                | Details                                                                                   |
| :---                  | :---                                                                                      |
| Primary Key           | Composite: (order_id, order_item_id) (112,650 rows across 98,666 unique orders)           |
| Relationships         | order_id -> orders · product_id -> products · seller_id -> sellers (0 orphans on all 3)   |
| Data Quality Note     | 383 zero-freight items (likely free shipping); 4 deadlines in 2019+ (3 orders); 12 >60d   |
| ETL Join Rule         | Aggregate to order_id before joining to order_payments to prevent revenue fan-out         |
| Business Applications | 1. Top/bottom products · 2. Basket size · 3. Demand forecasting · 4. Seller SLA tracking  |

---

### 4.5 Payments (olist_order_payments_dataset.csv)

#### Columns

| Column Name          | Data Type     | Description                                          | Business Purpose                             |
| :---                 | :---          | :---                                                 | :---                                         |
| order_id             | VARCHAR(32)   | Foreign key linking to Orders table                  | Links payment transactions to orders         |
| payment_sequential   | INT           | Sequence number for split payments (1 to 29)         | Tracks multi-voucher or multi-card checkouts |
| payment_type         | VARCHAR(30)   | Method (credit_card, boleto, voucher, debit_card...) | Measures customer payment preferences        |
| payment_installments | INT           | Number of installments chosen (0 to 24)              | Evaluates installment usage on orders        |
| payment_value        | DECIMAL(10,2) | Amount paid in BRL (0.00 to 13,664.08)               | Reconciles checkout totals and outliers      |

#### Keys, Relationships & Business Applications

| Aspect                | Details                                                                                   |
| :---                  | :---                                                                                      |
| Primary Key           | Composite: (order_id, payment_sequential) (103,886 rows across 99,440 unique orders)      |
| Relationships         | order_id -> orders (0 orphans; 4,446 split-payment rows; 1 order has no payment row)      |
| Payment Breakdown     | credit_card 76,795 · boleto 19,784 · voucher 5,775 · debit_card 1,529 · not_defined 3     |
| Data Quality Note     | 9 zero-value rows (6 voucher, 3 canceled not_defined); 2 zero-installment credit_card     |
| Reconciliation        | 98,089 exact · 317 <=0.10 BRL · 259 >0.10 BRL diff (241 over, 18 under vs. item+freight)  |
| Business Applications | 1. Payment method share · 2. Installment behavior · 3. Reconciliation · 4. Anomaly checks |

---

### 4.6 Reviews (olist_order_reviews_dataset.csv)

#### Columns

| Column Name             | Data Type    | Description                                         | Business Purpose                           |
| :---                    | :---         | :---                                                | :---                                       |
| review_id               | VARCHAR(32)  | Customer survey response identifier (98,410 unique) | Identifies individual review submissions   |
| order_id                | VARCHAR(32)  | Foreign key linking to Orders (98,673 unique)       | Connects satisfaction rating to order data |
| review_score            | INT          | Satisfaction rating from 1 to 5 stars (0 nulls)     | Tracks service quality and satisfaction    |
| review_comment_title    | VARCHAR(255) | Optional short title (87,656 nulls / 88.34%)        | Summarizes customer feedback themes        |
| review_comment_message  | TEXT         | Optional comment message (58,247 nulls / 58.70%)    | Captures detailed complaints and praise    |
| review_creation_date    | DATETIME     | Survey sent timestamp (99.91% at 00:00:00)          | Tracks post-delivery survey timing         |
| review_answer_timestamp | DATETIME     | Survey response timestamp (0 < creation_date)       | Measures customer response turnaround      |

#### Keys, Relationships & Business Applications

| Aspect                | Details                                                                                   |
| :---                  | :---                                                                                      |
| Primary Key           | Composite: (review_id, order_id) (99,224 rows; 0 exact dupes)                             |
| Relationships         | order_id -> orders (0 orphans; 768 orders have no review)                                 |
| Duplicate IDs         | 814 extra review_id rows (789 IDs, 0 score conflicts); 551 extra order_id rows (547 ord)  |
| Score Distribution    | 5★: 57.78% · 4★: 19.29% · 3★: 8.24% · 2★: 3.18% · 1★: 11.51% (mean 4.09, median 5.00)     |
| Data Quality Note     | Summarize per order_id on order joins; impute blank text fields with presence flags       |
| Business Applications | 1. Rating distribution · 2. Delay vs. score tests · 3. Repeat-buyer satisfaction analysis |

---

### 4.7 Products (olist_products_dataset.csv)

#### Columns

| Column Name                | Data Type    | Description                                         | Business Purpose                           |
| :---                       | :---         | :---                                                | :---                                       |
| product_id                 | VARCHAR(32)  | Unique identifier for each product SKU              | Links catalog metadata to order line items |
| product_category_name      | VARCHAR(100) | Portuguese category name (610 nulls; 73 unique)     | Groups products into commercial categories |
| product_name_lenght        | INT          | Title char length (610 nulls; raw typo -> length)   | Evaluates listing title completeness       |
| product_description_lenght | INT          | Desc char length (610 nulls; raw typo -> length)    | Evaluates listing description depth        |
| product_photos_qty         | INT          | Number of published listing photos (610 nulls)      | Analyzes listing quality vs. sales         |
| product_weight_g           | INT          | Packaged weight in grams (2 nulls, 4 zeros)         | Explains shipping freight charges          |
| product_length_cm          | INT          | Package length in centimeters (2 nulls)             | Computes package volume for logistics      |
| product_height_cm          | INT          | Package height in centimeters (2 nulls)             | Computes package volume for logistics      |
| product_width_cm           | INT          | Package width in centimeters (2 nulls)              | Computes package volume for logistics      |

#### Keys, Relationships & Business Applications

| Aspect                | Details                                                                                   |
| :---                  | :---                                                                                      |
| Primary Key           | product_id (32,951 unique products; all 32,951 appear in order_items)                     |
| Relationships         | Referenced by order_items.product_id (0 orphans); LEFT JOIN to category_translation       |
| Missing & Zero Blocks | 610 metadata nulls + 2 dim nulls (1 overlap = 611 products); 4 zero weights (bed/bath)    |
| Category & Typo Note  | 13 products in 2 unmapped categories (24 items, BRL 5,514.48); rename *_lenght -> *_length|
| ETL Imputation Rule   | Label null cats 'uncategorized'; impute missing/zero dims by category median (global fb)  |
| Business Applications | 1. Category Pareto revenue · 2. Demand forecasting · 3. Freight vs. weight/volume models  |

---

### 4.8 Sellers (olist_sellers_dataset.csv)

#### Columns

| Column Name            | Data Type    | Description                                        | Business Purpose                           |
| :---                   | :---         | :---                                               | :---                                       |
| seller_id              | VARCHAR(32)  | Unique identifier for each marketplace merchant    | Tracks merchant volume and fulfillment     |
| seller_zip_code_prefix | VARCHAR(5)   | First five digits of seller ZIP code (raw int64)   | Maps seller warehouse locations            |
| seller_city            | VARCHAR(100) | City where the seller operates (611 raw unique)    | Identifies major merchant hubs             |
| seller_state           | CHAR(2)      | Two-letter Brazilian state code (23 unique)        | Compares regional supply vs. demand        |

#### Keys, Relationships & Business Applications

| Aspect                | Details                                                                                   |
| :---                  | :---                                                                                      |
| Primary Key           | seller_id (3,095 unique sellers; all 3,095 appear in order_items)                         |
| Relationships         | Referenced by order_items.seller_id (0 orphans); LEFT JOIN geolocation (7 ZIPs unmapped)  |
| Data Quality Note     | Zero-pad ZIP to 5 chars; city cleaning collapses 5 variants (21 have other chars)         |
| Business Applications | 1. Top merchant concentration · 2. Supply vs. demand states · 3. Dispatch SLA evaluation  |

---

### 4.9 Product Category Translation (product_category_name_translation.csv)

#### Columns

| Column Name                   | Data Type    | Description                                     | Business Purpose                            |
| :---                          | :---         | :---                                            | :---                                        |
| product_category_name         | VARCHAR(100) | Original category name in Portuguese (71 rows)  | Join key matching products table            |
| product_category_name_english | VARCHAR(100) | Standardized category name in English (71 rows) | Readable labels for SQL views and Power BI  |

#### Keys, Relationships & Business Applications

| Aspect                | Details                                                                                   |
| :---                  | :---                                                                                      |
| Primary Key           | product_category_name (71 rows; 0 nulls; 0 duplicates)                                    |
| Relationships         | Lookup table for products.product_category_name via LEFT JOIN                             |
| Missing Active Cats   | portateis_cozinha_e_preparadores_de_alimentos (10) and pc_gamer (3) added during ETL      |
| Business Applications | 1. English category labels in SQL & Power BI · 2. Full revenue coverage (73 categories)   |