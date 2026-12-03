\# Raw Data Documentation



\## 1. `olist\_orders\_dataset`



\### Business Purpose



Stores the main information about customer orders, including order status and timestamps related to the purchase and delivery lifecycle.



\### Primary Key



\- Candidate Primary Key: `order\_id`



\### Relationships



\- `customer\_id` → `olist\_customers\_dataset.customer\_id`

\- Parent table for `olist\_order\_items\_dataset`

\- Parent table for `olist\_order\_payments\_dataset`

\- Parent table for `olist\_order\_reviews\_dataset`



\### Data Quality Findings



\- Some timestamp columns contain NULL values.

\- Missing timestamps may indicate that an order has not reached the corresponding lifecycle stage.

\- Order status must be considered when evaluating timestamp completeness.

\- Order status values should be validated against an accepted list.



\---



\## 2. `olist\_order\_items\_dataset`



\### Business Purpose



Stores individual products included in each order, including product, seller, price, freight value and shipping deadline.



\### Primary Key



\- Candidate Composite Key: `order\_id`, `order\_item\_id`



\### Relationships



\- `order\_id` → `olist\_orders\_dataset.order\_id`

\- `product\_id` → `olist\_products\_dataset.product\_id`

\- `seller\_id` → `olist\_sellers\_dataset.seller\_id`



\### Data Quality Findings



\- Multiple records per `order\_id` are expected.

\- `order\_item\_id` is sequential within an order.

\- Price and freight values should be checked for invalid or unexpected values.

\- The relationship between `order\_id` and `order\_item\_id` must be validated.



\---



\## 3. `olist\_customers\_dataset`



\### Business Purpose



Stores customer information, including customer identifiers and geographical attributes such as ZIP code prefix, city and state.



\### Primary Key



\- Candidate Primary Key: `customer\_id`



\### Relationships



\- `customer\_id` is referenced by `olist\_orders\_dataset.customer\_id`.

\- `customer\_unique\_id` identifies the same customer across potentially multiple customer records.



\### Data Quality Findings



\- `customer\_unique\_id` is not necessarily unique.

\- ZIP code prefixes do not represent complete postal addresses.

\- City and state values should be checked for consistency.

\- Customer records should be checked for duplicate identifiers.



\---



\## 4. `olist\_products\_dataset`



\### Business Purpose



Stores product master data, including product category and physical characteristics such as weight and dimensions.



\### Primary Key



\- Candidate Primary Key: `product\_id`



\### Relationships



\- `product\_id` is referenced by `olist\_order\_items\_dataset.product\_id`.

\- `product\_category\_name` → `product\_category\_name\_translation.product\_category\_name`



\### Data Quality Findings



\- Some product attributes contain NULL values.

\- Product category information may be missing.

\- Physical measurements should be checked for NULL, zero and unexpected values.

\- Source column names contain spelling inconsistencies such as `product\_name\_lenght`.

\- Raw ingestion must preserve the original source column names and values.



\---



\## 5. `olist\_sellers\_dataset`



\### Business Purpose



Stores seller information, including seller identifiers and geographical attributes.



\### Primary Key



\- Candidate Primary Key: `seller\_id`



\### Relationships



\- `seller\_id` is referenced by `olist\_order\_items\_dataset.seller\_id`.



\### Data Quality Findings



\- ZIP code prefixes are not complete geographical addresses.

\- City and state values should be checked for consistency.

\- Geographical information may require additional validation.

\- Seller identifiers should be checked for duplicates.



\---



\## 6. `olist\_order\_payments\_dataset`



\### Business Purpose



Stores payment transaction information associated with customer orders, including payment type, installments and payment value.



\### Primary Key



\- Candidate Composite Key: `order\_id`, `payment\_sequential`



\### Relationships



\- `order\_id` → `olist\_orders\_dataset.order\_id`



\### Data Quality Findings



\- Multiple payment records per order are expected.

\- Payment values should be checked for zero, negative and unexpected amounts.

\- Payment types should be validated against accepted values.

\- Installment values should be checked for valid ranges.

\- The total payment value per order should be compared with order item values.



\---



\## 7. `olist\_order\_reviews\_dataset`



\### Business Purpose



Stores customer feedback and ratings associated with orders, including review scores, comments and timestamps.



\### Primary Key



\- Candidate Primary Key: `review\_id`



\### Relationships



\- `order\_id` → `olist\_orders\_dataset.order\_id`



\### Data Quality Findings



\- Review title and message columns may contain NULL values.

\- Multiple reviews may be associated with an order.

\- Review scores should be validated against the expected range of 1 to 5.

\- The uniqueness of `review\_id` must be verified during profiling.

\- Review timestamps should be checked for valid date values.



\---



\## 8. `olist\_geolocation\_dataset`



\### Business Purpose



Stores geographical coordinates associated with Brazilian ZIP code prefixes, including latitude, longitude, city and state.



\### Primary Key



\- No natural unique primary key identified.

\- `geolocation\_zip\_code\_prefix` alone is not unique.

\- A surrogate key or standardized lookup table may be created in the Silver layer.



\### Relationships



\- `olist\_customers\_dataset.customer\_zip\_code\_prefix`

&#x20; → `olist\_geolocation\_dataset.geolocation\_zip\_code\_prefix`

\- `olist\_sellers\_dataset.seller\_zip\_code\_prefix`

&#x20; → `olist\_geolocation\_dataset.geolocation\_zip\_code\_prefix`



\### Data Quality Findings



\- Multiple geographical records can exist for the same ZIP code prefix.

\- Duplicate records may exist.

\- Latitude and longitude values require geographical validation.

\- City and state information may contain inconsistencies.

\- A deduplication or aggregation strategy is required before analytical use.



\---



\## 9. `product\_category\_name\_translation`



\### Business Purpose



Provides English translations for the original Portuguese product category names.



\### Primary Key



\- Candidate Primary Key: `product\_category\_name`



\### Relationships



\- `olist\_products\_dataset.product\_category\_name`

&#x20; → `product\_category\_name\_translation.product\_category\_name`



\### Data Quality Findings



\- Some product categories may not have a corresponding translation.

\- Category names should be checked for consistency between both datasets.

\- Missing translations should be preserved and handled during Silver transformation.

\- Translation is a reference lookup and should not be treated as the source of product records.



\---



\## General Raw Layer Principles



\- Raw data must be preserved without changing business meaning.

\- Original column names and source values must be retained.

\- Data cleaning and standardization belong to the Silver layer.

\- Primary keys marked as `Candidate` must be validated before final modeling.

\- Foreign key relationships must be checked before building analytical datasets.



## Referential Integrity Results

All tested foreign-key relationships returned zero missing target values.

| Relationship | Missing Values |
|---|---:|
| orders.customer_id → customers.customer_id | 0 |
| order_items.order_id → orders.order_id | 0 |
| order_items.product_id → products.product_id | 0 |
| order_items.seller_id → sellers.seller_id | 0 |
| payments.order_id → orders.order_id | 0 |
| reviews.order_id → orders.order_id | 0 |

