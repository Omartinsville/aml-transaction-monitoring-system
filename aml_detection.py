import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------------
# LOAD DATA
# -----------------------------------

df = pd.read_csv("transactions.csv")

alerts = []

# -----------------------------------
# RULE 1 — Large Transactions
# -----------------------------------

THRESHOLD = 10000

large_txns = df[df["amount"] > THRESHOLD]

for _, row in large_txns.iterrows():

    alerts.append({
        "txn_id": row["txn_id"],
        "customer_id": row["customer_id"],
        "reason": "Large transaction",
        "risk_score": 40
    })

# -----------------------------------
# RULE 2 — Suspicious Countries
# -----------------------------------

high_risk = ["Russia", "Iran"]

suspicious_country = df[df["country"].isin(high_risk)]

for _, row in suspicious_country.iterrows():

    alerts.append({
        "txn_id": row["txn_id"],
        "customer_id": row["customer_id"],
        "reason": "High-risk country",
        "risk_score": 50
    })

# -----------------------------------
# RULE 3 — Structuring / Smurfing
# -----------------------------------

structured = df[
    (df["amount"] > 9000) &
    (df["amount"] < 10000)
]

grouped = structured.groupby("customer_id").size()

for customer, count in grouped.items():

    if count >= 3:

        alerts.append({
            "txn_id": "MULTIPLE",
            "customer_id": customer,
            "reason": "Possible structuring",
            "risk_score": 60
        })

# -----------------------------------
# RULE 4 — Rapid Transactions
# -----------------------------------

df["timestamp"] = pd.to_datetime(df["timestamp"])

df = df.sort_values(by=["customer_id", "timestamp"])

for customer_id, group in df.groupby("customer_id"):

    group = group.sort_values("timestamp")

    for i in range(1, len(group)):

        current_time = group.iloc[i]["timestamp"]
        previous_time = group.iloc[i - 1]["timestamp"]

        diff = (
            current_time - previous_time
        ).total_seconds() / 60

        if diff <= 5:

            alerts.append({
                "txn_id": group.iloc[i]["txn_id"],
                "customer_id": customer_id,
                "reason": "Rapid transactions",
                "risk_score": 30
            })

# -----------------------------------
# CREATE ALERTS DATAFRAME
# -----------------------------------

alerts_df = pd.DataFrame(alerts)

# -----------------------------------
# SAVE ALERTS
# -----------------------------------

alerts_df.to_csv("alerts.csv", index=False)

# -----------------------------------
# CUSTOMER RISK TABLE
# -----------------------------------

customer_risk = alerts_df.groupby(
    "customer_id"
)["risk_score"].sum().reset_index()

customer_risk = customer_risk.sort_values(
    by="risk_score",
    ascending=False
)

customer_risk.to_csv(
    "customer_risk.csv",
    index=False
)

# -----------------------------------
# CREATE CHARTS FOLDER
# -----------------------------------

os.makedirs("charts", exist_ok=True)

# -----------------------------------
# ALERT CHART
# -----------------------------------

alert_counts = alerts_df["reason"].value_counts()

plt.figure(figsize=(8, 5))

alert_counts.plot(kind="bar")

plt.title("AML Alerts by Type")

plt.xlabel("Alert Type")

plt.ylabel("Count")

plt.tight_layout()

plt.savefig("charts/alerts_by_reason.png")

# -----------------------------------
# OUTPUT
# -----------------------------------

print("\nTop Risky Customers:\n")

print(customer_risk.head())

print("\nAML detection completed.")