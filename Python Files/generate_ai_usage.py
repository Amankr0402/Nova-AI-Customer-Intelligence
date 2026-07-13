import pandas as pd
import random
import os
from faker import Faker

fake = Faker()

random.seed(42)
Faker.seed(42)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

customers = pd.read_csv(
    os.path.join(BASE_DIR, "data", "raw", "customers.csv")
)

features = [
    "Chat",
    "Image Generator",
    "PDF Summary",
    "Code Assistant",
    "Translation"
]

usage = []

usage_id = 1

for _, row in customers.iterrows():

    customer_id = row["CustomerID"]

    num_records = random.randint(3, 8)

    for _ in range(num_records):

        feature = random.choice(features)

        usage.append({

            "UsageID": f"USE{usage_id:06}",

            "CustomerID": customer_id,

            "Feature": feature,

            "TokensUsed": random.randint(100,5000),

            "ResponseTimeSeconds": round(random.uniform(0.5,8.0),2)

        })

        usage_id += 1

usage_df = pd.DataFrame(usage)

output = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "ai_usage.csv"
)

usage_df.to_csv(output,index=False)

print("✅ ai_usage.csv created successfully!")

print(usage_df.head())