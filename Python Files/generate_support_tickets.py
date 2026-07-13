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

issue_types = [
    "Login Issue",
    "Payment Problem",
    "Bug Report",
    "Feature Request",
    "Billing Query"
]

priorities = [
    "Low",
    "Medium",
    "High"
]

statuses = [
    "Open",
    "In Progress",
    "Closed"
]

tickets = []

ticket_id = 1

for _, row in customers.iterrows():

    customer_id = row["CustomerID"]

    # Some customers never contact support
    num_tickets = random.randint(0, 3)

    for _ in range(num_tickets):

        tickets.append({

            "TicketID": f"TIC{ticket_id:06}",

            "CustomerID": customer_id,

            "IssueType": random.choice(issue_types),

            "Priority": random.choice(priorities),

            "Status": random.choice(statuses),

            "CreatedDate": fake.date_between(
                start_date="-2y",
                end_date="today"
            )

        })

        ticket_id += 1

tickets_df = pd.DataFrame(tickets)

output = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "support_tickets.csv"
)

tickets_df.to_csv(output, index=False)

print("✅ support_tickets.csv created successfully!")

print(tickets_df.head())