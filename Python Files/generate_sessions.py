import pandas as pd
import random
import os
from faker import Faker

fake = Faker()

random.seed(42)
Faker.seed(42)

# Project path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Read customers
customers_path = os.path.join(BASE_DIR, "data", "raw", "customers.csv")

customers = pd.read_csv(customers_path)

sessions = []

session_id = 1

for _, row in customers.iterrows():

    customer_id = row["CustomerID"]

    # Each customer has 5–15 sessions
    num_sessions = random.randint(5, 15)

    for _ in range(num_sessions):

        login_date = fake.date_between(
            start_date="-6M",
            end_date="today"
        )

        session_duration = random.randint(5, 180)

        device = random.choice([
            "Desktop",
            "Mobile",
            "Tablet"
        ])

        sessions.append({

            "SessionID": f"SES{session_id:06}",

            "CustomerID": customer_id,

            "LoginDate": login_date,

            "SessionDurationMinutes": session_duration,

            "Device": device

        })

        session_id += 1

sessions_df = pd.DataFrame(sessions)

output_path = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "sessions.csv"
)

sessions_df.to_csv(output_path, index=False)

print("✅ sessions.csv created successfully!")

print(sessions_df.head())