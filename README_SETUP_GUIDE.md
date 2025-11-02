# AWS Data Pipeline Framework – Setup & Deployment Guide

## 🚀 Overview
This framework simulates a real-world Data Engineering pipeline using AWS (S3, RDS, Redshift, Glue) with Airflow orchestration and Terraform infrastructure.

---

## 🧱 Project Structure
```
aws_data_pipeline_framework/
│
├── config/                # Configuration and DB connection
├── extract/               # Extract data from multiple sources
├── transform/             # Data cleaning and transformation logic
├── load/                  # Load data to RDS/Redshift
├── utils/                 # AWS helpers and logging setup
├── dags/                  # Airflow DAGs for orchestration
├── infra/                 # Terraform setup for AWS infra
├── data/                  # Sample customer CSV data
├── logs/                  # Execution logs
├── main.py                # Manual pipeline runner
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variables template
└── README.md              # Documentation
```

---

## ⚙️ Prerequisites

### 🔸 Software
- Python 3.8+
- Terraform v1.0+
- AWS CLI (configured)
- Docker (for Airflow)

### 🔸 Python Dependencies
```bash
pip install -r requirements.txt
```

### 🔸 AWS Setup
```bash
aws configure
cp .env.example .env
```
Edit `.env` with your AWS and database credentials.

---

## 🧩 Step 1: Deploy AWS Infrastructure (Terraform)
```bash
cd infra
terraform init
terraform plan
terraform apply
```
✅ Creates S3 bucket, IAM roles, RDS, Redshift, Glue components.

---

## 🧩 Step 2: Airflow Setup

### Option 1: Run Locally with Docker
```bash
docker-compose up -d
```
Copy DAGs:
```bash
cp -r dags/* ~/airflow/dags/
```
Access Airflow UI: [http://localhost:8080](http://localhost:8080)

Enable DAGs:
- `etl_pipeline_local_dag`
- `glue_job_trigger_dag`

---

## 🧩 Step 3: Run ETL Locally
```bash
python main.py --csv data/customer_data.csv
```
✅ Extract → Transform → Load → RDS/Redshift

---

## 🧩 Step 4: Trigger Glue Job via Airflow
Open Airflow → Run DAG → `glue_job_trigger_dag`

AWS Glue job starts automatically:
```python
boto3.client('glue').start_job_run(JobName='glue-etl-job')
```

---

## 🧩 Step 5: Validate Loaded Data
```bash
psql -h <hostname> -U <username> -d <dbname>
```
```sql
SELECT * FROM customers;
```

---

## 🧠 Key Modules
| Module | Purpose |
|---------|----------|
| `extract/` | Get data from CSV (local/S3) and APIs |
| `transform/` | Clean, cast types, remove duplicates |
| `load/` | Insert data into RDS/Redshift |
| `dags/` | Airflow automation & Glue triggers |
| `infra/` | Terraform provisioning |
| `utils/` | Logging & AWS helper functions |

---

## 🧰 Environment Variables
```
RDS_HOST=
RDS_USER=
RDS_PASSWORD=
RDS_DB=
REDSHIFT_HOST=
REDSHIFT_USER=
REDSHIFT_PASSWORD=
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
```

---

## 🧹 Cleanup
```bash
terraform destroy
```

---

## 🚀 Future Enhancements
- Add PySpark-based Glue transformations  
- Great Expectations for data quality  
- GitLab CI/CD pipeline  
- Data lineage tracking (OpenMetadata)
