# generate_data.py

import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

transactions = []

countries = [
    "Nigeria",
    "USA",
    "UK",
    "Canada",
    "Russia",
    "Iran",
    "China",
    "UAE"
]

for i in range(1500):

    customer_id = random.randint(1000, 1020)

    amount = round(random.uniform(10, 20000), 2)

    country = random.choice(countries)

    txn_time = datetime.now() - timedelta(
        minutes=random.randint(0, 10000)
    )

    transaction = {
        "txn_id": i + 1,
        "customer_id": customer_id,
        "customer_name": fake.name(),
        "amount": amount,
        "country": country,
        "timestamp": txn_time
    }

    transactions.append(transaction)
# aml_detection.py

import pandas as pd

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
        "reason": "Large transaction"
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
        "reason": "High-risk country"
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
            "reason": "Possible structuring"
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

        diff = (current_time - previous_time).seconds / 60

        if diff <= 5:

            alerts.append({
                "txn_id": group.iloc[i]["txn_id"],
                "customer_id": customer_id,
                "reason": "Rapid transactions"
            })
            # add fake suspicious transactions

for _ in range(5):

    transactions.append({
        "txn_id": len(transactions) + 1,
        "customer_id": 9999,
        "customer_name": "Fake Criminal",
        "amount": 9900,
        "country": "Iran",
        "timestamp": datetime.now()
    })
# -----------------------------------
# SAVE ALERTS
# -----------------------------------

alerts_df = pd.DataFrame(alerts)

alerts_df.to_csv("alerts.csv", index=False)

print(alerts_df.head())
print("\nAML detection completed.")
df = pd.DataFrame(transactions)

df.to_csv("transactions.csv", index=False)

print("Fake transaction dataset created.")