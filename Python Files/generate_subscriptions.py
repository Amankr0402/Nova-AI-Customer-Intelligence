import pandas as pd
import random
import os
from faker import Faker

fake = Faker()

random.seed(42)
Faker.seed(42)

# Read customers table
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

customers_path = os.path.join(BASE_DIR, "data", "raw", "customers.csv")

customers = pd.read_csv(customers_path)

subscriptions = []

for i, row in customers.iterrows():

    customer_id = row["CustomerID"]
    plan = row["CurrentPlan"]

    # Price based on plan
    if plan == "Free":
        price = 0
    elif plan == "Starter":
        price = 19
    elif plan == "Pro":
        price = 49
    else:
        price = 99

    billing_cycle = random.choice(["Monthly", "Yearly"])

    payment_status = random.choices(
        ["Paid", "Pending", "Failed"],
        weights=[90, 7, 3]
    )[0]

    start_date = fake.date_between(
        start_date="-2y",
        end_date="-30d"
    )

    renewal_date = fake.date_between(
        start_date="today",
        end_date="+1y"
    )

    subscriptions.append({

        "SubscriptionID": f"SUB{i+1:05}",

        "CustomerID": customer_id,

        "Plan": plan,

        "BillingCycle": billing_cycle,

        "Price": price,

        "StartDate": start_date,

        "RenewalDate": renewal_date,

        "PaymentStatus": payment_status

    })

subscriptions_df = pd.DataFrame(subscriptions)

output_path = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "subscriptions.csv"
)

subscriptions_df.to_csv(output_path, index=False)

print("✅ subscriptions.csv created successfully!")

print(subscriptions_df.head())