# AML Transaction Monitoring System

A beginner Anti-Money Laundering (AML) analytics project built with Python, pandas, and Streamlit.

## Features

- Fake banking transaction generation
- Large transaction detection
- High-risk country detection
- Structuring/smurfing detection
- Rapid transaction detection
- Customer risk scoring
- AML dashboard using Streamlit
- Alert visualization charts

---

## Technologies Used

- Python
- pandas
- matplotlib
- Streamlit
- Faker

---

## AML Rules Implemented

### 1. Large Transactions
Flags transactions above $10,000.

### 2. High-Risk Countries
Flags transactions involving:
- Russia
- Iran

### 3. Structuring / Smurfing
Detects repeated transactions between $9,000 and $10,000.

### 4. Rapid Transactions
Detects multiple transfers occurring within 5 minutes.

---

## Risk Scoring

| Rule | Score |
|------|------|
| Large transaction | 40 |
| High-risk country | 50 |
| Structuring | 60 |
| Rapid transfer | 30 |

---

## Run the Project

### Install dependencies

```bash
pip install -r requirements.txt
```

### Generate data

```bash
python generate_data.py
```

### Run AML detection

```bash
python aml_detection.py
```

### Run dashboard

```bash
streamlit run app.py
```

---

## Future Improvements

- Machine learning anomaly detection
- PostgreSQL integration
- Real-time monitoring
- Geolocation analysis
- Docker deployment