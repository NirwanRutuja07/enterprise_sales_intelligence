# Enterprise Sales & Operations Intelligence Platform

A portfolio-grade, locally runnable enterprise analytics project demonstrating:

- Python application development
- Pandas / NumPy data analysis
- ETL and data quality validation
- PostgreSQL data warehouse design
- Analytical SQL
- FastAPI REST APIs
- Logging and exception handling
- Unit testing with pytest
- Customer RFM segmentation
- Statistical analysis
- Power BI-ready output datasets

## Architecture

Raw CSVs -> Python ETL -> Validation -> PostgreSQL -> Analytics -> FastAPI -> Power BI

## Project structure

```text
enterprise-sales-intelligence/
├── data/raw/              # generated source files
├── data/processed/        # cleaned output files
├── src/
│   ├── ingestion/
│   ├── transformation/
│   ├── validation/
│   ├── analysis/
│   ├── database/
│   └── api/
├── sql/
├── tests/
├── config/
├── notebooks/
├── reports/
├── requirements.txt
└── README.md
```

## 1. Create environment

### Windows

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 2. Generate realistic sample data

```bash
python -m src.ingestion.generate_data
```

This creates customers, products, suppliers, orders and order_items in `data/raw/`.

## 3. Run the ETL pipeline

```bash
python -m src.pipeline
```

The pipeline:

1. Reads raw CSV files
2. Cleans and standardizes data
3. Validates quality
4. Builds the sales fact dataset
5. Writes processed CSVs
6. Produces a data quality report
7. Produces KPI and RFM outputs
8. Writes execution logs

## 4. Run analysis

```bash
python -m src.analysis.sales_analysis
```

Outputs are written to `reports/`.

## 5. Run tests

```bash
pytest -q
```

## 6. PostgreSQL setup

Create a database named `sales_intelligence`.

Then run:

```bash
psql -U postgres -d sales_intelligence -f sql/schema.sql
```

Load the processed CSVs using your preferred PostgreSQL import method.

A convenient alternative is the Python loader:

```bash
python -m src.database.load_postgres
```

Set environment variables first:

```text
DB_HOST=localhost
DB_PORT=5432
DB_NAME=sales_intelligence
DB_USER=postgres
DB_PASSWORD=your_password
```

## 7. Start FastAPI

```bash
uvicorn src.api.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

Available endpoints include:

- `GET /health`
- `GET /kpis`
- `GET /sales/monthly`
- `GET /products/top`
- `GET /customers/top`
- `GET /customers/{customer_id}`
- `GET /customers/{customer_id}/orders`
- `GET /analytics/rfm`

## 8. Power BI

Connect Power BI to PostgreSQL and use the analytical views in `sql/views.sql`.

Suggested pages:

1. Executive Summary
2. Sales Analysis
3. Customer Analytics
4. Operations

## Business questions

The project should answer:

- What is total revenue and profit?
- Which products and categories drive revenue?
- Which regions perform best?
- Which customers are high value?
- What is the repeat-customer rate?
- Which suppliers have poor performance?
- What is the cancellation rate?
- How is monthly revenue changing?
- Are customer segments significantly different in spending?
- Which customers are at risk?

## Production improvements to add as practice

After the base project works, add:

- Docker
- Airflow
- CI/CD with GitHub Actions
- Redis caching
- JWT authentication
- PostgreSQL indexes and query tuning
- Incremental ETL
- API pagination
- Structured JSON logging
- Cloud deployment
