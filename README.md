

# 🌦️ Real-Time Weather Data Pipeline

## 📌 Project Overview

This project implements a **real-time data engineering pipeline** that extracts weather data from a live API and prepares it for storage, transformation, and analytics.

The objective is to simulate a **modern data engineering workflow** similar to what is used in production analytics platforms.

The pipeline follows a modular architecture where:

* Data is **extracted from a live weather API**
* Processed using **Python scripts**
* Loaded into a **PostgreSQL database**
* Transformed using **dbt**
* Scheduled and automated using **Apache Airflow**
* Prepared for **future analytics and dashboards**

This repository currently focuses on the **data ingestion layer**, with future enhancements planned for **storage, orchestration, and transformations**.

---

# 🏗️ Pipeline Architecture

The following diagram illustrates the high-level architecture of the data pipeline.

![Pipeline Architecture](images/architecture-diagram.png)

### Data Flow

```
Weatherstack API
        │
        ▼
Python Data Extraction
        │
        ▼
Data Processing / Cleaning
        │
        ▼
PostgreSQL Data Warehouse
        │
        ▼
dbt Transformations
        │
        ▼
Analytics / Dashboards
```

This architecture mirrors a **modern ELT data stack** commonly used in data engineering environments.

---

# 🛠️ Technology Stack

| Layer            | Technology       | Purpose                          |
| ---------------- | ---------------- | -------------------------------- |
| Data Source      | Weatherstack API | Real-time weather data           |
| Ingestion        | Python           | API extraction and processing    |
| Environment      | python-dotenv    | Secure API key management        |
| Storage          | PostgreSQL       | Relational data warehouse        |
| Transformation   | dbt              | Data modeling and transformation |
| Orchestration    | Apache Airflow   | Workflow scheduling              |
| Containerization | Docker           | Environment standardization      |

---

# 📂 Project Structure

```
weather_data_pipeline_project/
│
├── api_request/
│   ├── __init__.py
│   ├── api_request.py        # Python module for API data extraction
│   └── insert_record.py      # Script that triggers the API request
│
├── images/
│   └── architecture-diagram.png
│
├── .env                      # API credentials (not committed)
├── .env_example              # Example environment variables
├── requirements.txt
└── README.md
```

---

# ⚙️ Environment Setup

## 1️⃣ Update System Packages

```bash
sudo apt update
sudo apt full-upgrade
```

---

## 2️⃣ Verify Python Installation

Check Python version:

```bash
python3 --version
```

Verify pip installation:

```bash
pip --version
```

If pip is missing:

```bash
sudo apt install python3-pip
```

---

## 3️⃣ Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate the environment:

```bash
source .venv/bin/activate
```

---

## 4️⃣ Install Project Dependencies

```bash
pip install -r requirements.txt
```

Example dependencies include:

```
requests
python-dotenv
```

---

# 🔑 Environment Variables

The project uses **environment variables** to store the API key securely.

Install dotenv support:

```bash
pip install python-dotenv
```

Create a `.env` file:

```
WEATHERSTACK_API_KEY=YOUR_API_KEY
```

Example `.env_example` file:

```
WEATHERSTACK_API_KEY=YOUR_API_KEY
```

⚠️ **Important**

The `.env` file should **not be committed to GitHub**.
Add it to `.gitignore`.

---

# 🌍 Data Source

Weather data is retrieved from the **Weatherstack API**.

[https://weatherstack.com/](https://weatherstack.com/)

The API provides:

* Temperature
* Wind speed
* Humidity
* Weather description
* Location metadata
* Air quality data

---

# 🚀 Running the Pipeline

Navigate to the API ingestion folder:

```bash
cd api_request
```

Run the ingestion script:

```bash
python3 insert_record.py
```

Example output:

```
City: New York
Temperature: 18°C
Weather: Clear
----------------------------------------
```

---

# ✅ Project Progress

## Data Ingestion Layer (Completed)

* [x] Create Python API extraction module
* [x] Secure API key using `.env`
* [x] Fetch real-time weather data
* [x] Structure the project repository
* [x] Implement ingestion script (`insert_record.py`)

---

## Data Storage Layer (Next Step)

* [ ] Design PostgreSQL schema
* [ ] Create database tables
* [ ] Implement Python database connector
* [ ] Insert API data into database
* [ ] Handle duplicate and incremental records

---

## Future Pipeline Enhancements

* [ ] Automate ingestion using **Apache Airflow**
* [ ] Implement **dbt transformations**
* [ ] Containerize services using **Docker**
* [ ] Add **data quality validation**
* [ ] Build analytics dashboards

---

# 📈 Roadmap

The project will evolve into a **complete modern data pipeline**:

1️⃣ API Data Ingestion (Python)
2️⃣ Data Storage in PostgreSQL
3️⃣ Pipeline Scheduling with Airflow
4️⃣ Data Transformation using dbt
5️⃣ Visualization and Analytics

---

# 👤 Author

**Eric Maniraguha**

Research Associate — CyLab Africa
Instructor — Adventist University of Central Africa

---

# 🚀 Future Extensions

This repository will later include:

* **Airflow DAG pipelines**
* **PostgreSQL warehouse schema**
* **dbt modeling layer**
* **Dockerized modern data stack**

These enhancements will transform the project into a **production-grade data engineering pipeline**.

---


# realtime_weather_pipeline
