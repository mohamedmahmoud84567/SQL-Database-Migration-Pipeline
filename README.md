# Relational Database Migration & ETL Pipeline (Laravel to React/PHP)

An End-to-End database migration utility designed to extract transactional user logs from a legacy PHP Laravel relational schema, transform/parse schema structures, and safely load them into a modernized SQL layout while ensuring strict Data Integrity.

## 🏗️ Architectural Overview & Business Logic
The client required migrating user data from an outdated application database to a production-ready modernized schema. The main engineering challenge was converting raw string blocks (e.g., monolithic full names) and schema attributes into separate normalized relational entities without corrupting production entries.

## 🛠️ Tech Stack & Tooling
* **Python 3.x** - Core ETL (Extract, Transform, Load) Pipeline logic
* **SQLite / SQL** - Target and source database simulation environments
* **Standard Datetime Libraries** - Dynamic migration timestamp mapping

## 🚀 Engineered Pipeline Features
* **Schema Restructuring & Normalization**: Automatically extracts monolithic full names and splits them into distinct `first_name` and `last_name` columns required by the new target architecture.
* **Idempotency & Data Integrity**: Integrated SQL `IntegrityError` safeguards to automatically isolate and flag duplicated records, preventing pipeline failure or dirty data leakage during massive batch migrations.
* **Operational Decoupling**: Built isolated architectural blueprint schema assets independently (`sql_scripts/`) for system documentation.
