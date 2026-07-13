import pandas as pd
import random
import os
from faker import Faker

# -----------------------------
# Initialize Faker
# -----------------------------
fake = Faker()

random.seed(42)
Faker.seed(42)

# -----------------------------
# Configuration
# -----------------------------
NUM_CUSTOMERS = 10000
NUM_ORGANIZATIONS = 2000

organization_ids = [
    f"ORG{i:05}" for i in range(1, NUM_ORGANIZATIONS + 1)
]

countries = [
    "India",
    "USA",
    "Canada",
    "UK",
    "Germany",
    "Australia",
    "Singapore",
    "UAE"
]

industries = [
    "IT",
    "Finance",
    "Healthcare",
    "Education",
    "Retail",
    "Marketing",
    "Manufacturing"
]

job_titles = [
    "Data Analyst",
    "Business Analyst",
    "Data Scientist",
    "Software Engineer",
    "Marketing Manager",
    "Product Manager",
    "Student",
    "HR Manager",
    "Financial Analyst",
    "Consultant"
]

experience_levels = [
    "Beginner",
    "Intermediate",
    "Advanced"
]

signup_sources = [
    "Google",
    "LinkedIn",
    "YouTube",
    "Referral",
    "Facebook",
    "Instagram",
    "Direct"
]

customers = []

# -----------------------------
# Generate Customers
# -----------------------------
for i in range(1, NUM_CUSTOMERS + 1):

    age = random.randint(18, 65)

    # Subscription Plan Logic
    if age <= 22:
        plan = random.choices(
            ["Free", "Starter"],
            weights=[70, 30]
        )[0]

    elif age <= 35:
        plan = random.choices(
            ["Starter", "Pro"],
            weights=[60, 40]
        )[0]

    elif age <= 50:
        plan = random.choices(
            ["Pro", "Team"],
            weights=[70, 30]
        )[0]

    else:
        plan = random.choices(
            ["Starter", "Pro", "Team"],
            weights=[30, 50, 20]
        )[0]

    # -----------------------------
    # Business Logic
    # -----------------------------
    job_title = random.choice(job_titles)

    experience = random.choices(
        experience_levels,
        weights=[35, 45, 20]
    )[0]

    signup_source = random.choice(signup_sources)

    if plan == "Free":
        monthly_usage = round(random.uniform(1, 10), 1)

    elif plan == "Starter":
        monthly_usage = round(random.uniform(10, 40), 1)

    elif plan == "Pro":
        monthly_usage = round(random.uniform(40, 100), 1)

    else:
        monthly_usage = round(random.uniform(80, 200), 1)

    email_verified = random.choices(
        [True, False],
        weights=[95, 5]
    )[0]

    last_login = fake.date_between(
        start_date="-30d",
        end_date="today"
    )

    # Health Score
    if monthly_usage >= 80:
        health_score = random.randint(85, 100)

    elif monthly_usage >= 40:
        health_score = random.randint(70, 84)

    elif monthly_usage >= 15:
        health_score = random.randint(55, 69)

    else:
        health_score = random.randint(30, 54)

    # Churn Risk
    if health_score >= 80:
        churn_risk = "Low"

    elif health_score >= 60:
        churn_risk = "Medium"

    else:
        churn_risk = "High"

    # -----------------------------
    # Customer Record
    # -----------------------------
    customer = {

        "CustomerID": f"CUST{i:05}",

        "OrganizationID": random.choice(organization_ids),

        "FirstName": fake.first_name(),

        "LastName": fake.last_name(),

        "Email": fake.unique.email(),

        "Age": age,

        "Gender": random.choice(["Male", "Female"]),

        "Country": random.choice(countries),

        "Industry": random.choice(industries),

        "JobTitle": job_title,

        "ExperienceLevel": experience,

        "SignupDate": fake.date_between(
            start_date="-3y",
            end_date="today"
        ),

        "LastLoginDate": last_login,

        "CurrentPlan": plan,

        "SignupSource": signup_source,

        "MonthlyAIUsageHours": monthly_usage,

        "EmailVerified": email_verified,

        "CustomerHealthScore": health_score,

        "ChurnRisk": churn_risk,

        "Status": random.choices(
            ["Active", "Inactive"],
            weights=[90, 10]
        )[0]
    }

    customers.append(customer)

# -----------------------------
# Create DataFrame
# -----------------------------
customers_df = pd.DataFrame(customers)

# -----------------------------
# Save CSV
# -----------------------------
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

output_dir = os.path.join(BASE_DIR, "data", "raw")
os.makedirs(output_dir, exist_ok=True)

output_file = os.path.join(
    output_dir,
    "customers.csv"
)

customers_df.to_csv(output_file, index=False)

print("✅ customers.csv created successfully!")
print(f"📁 Saved to: {output_file}")

print(customers_df.head())