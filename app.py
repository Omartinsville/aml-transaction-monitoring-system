import streamlit as st
import pandas as pd

# -----------------------------------
# LOAD FILES
# -----------------------------------

alerts = pd.read_csv("alerts.csv")

customer_risk = pd.read_csv(
    "customer_risk.csv"
)

# -----------------------------------
# PAGE TITLE
# -----------------------------------

st.title("AML Monitoring Dashboard")

# -----------------------------------
# KPIs
# -----------------------------------

st.subheader("Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Alerts",
    len(alerts)
)

col2.metric(
    "High Risk Customers",
    len(customer_risk)
)

col3.metric(
    "Highest Risk Score",
    customer_risk["risk_score"].max()
)

# -----------------------------------
# ALERT TABLE
# -----------------------------------

st.subheader("Alerts Table")

st.dataframe(alerts)

# -----------------------------------
# CUSTOMER RISK TABLE
# -----------------------------------

st.subheader("Customer Risk Scores")

st.dataframe(customer_risk)

# -----------------------------------
# ALERT CHART
# -----------------------------------

st.subheader("Alert Distribution")

alert_counts = alerts["reason"].value_counts()

st.bar_chart(alert_counts)