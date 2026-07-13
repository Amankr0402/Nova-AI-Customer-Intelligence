import pandas as pd
import os
import random
from faker import Faker

# Initialize Faker
fake = Faker()

# Make results reproducible
random.seed(42)
Faker.seed(42)

# Number of organizations
NUM_ORGANIZATIONS = 2000

industries = [
    "IT",
    "Finance",
    "Healthcare",
    "Education",
    "Retail",
    "Manufacturing",
    "Marketing"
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

company_suffix = [
    "Solutions",
    "Technologies",
    "Systems",
    "Analytics",
    "Labs",
    "Group",
    "Consulting",
    "Digital",
    "Software"
]

organizations = []

for i in range(1, NUM_ORGANIZATIONS + 1):

    company_name = (
        fake.company().split()[0] +
        " " +
        random.choice(company_suffix)
    )

    employees = random.randint(20, 5000)

    annual_revenue = employees * random.randint(20000, 80000)

    organization = {

        "OrganizationID": f"ORG{i:05}",

        "CompanyName": company_name,

        "Industry": random.choice(industries),

        "Country": random.choice(countries),

        "Employees": employees,

        "AnnualRevenue": annual_revenue

    }

    organizations.append(organization)

organizations_df = pd.DataFrame(organizations)
# Get the project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create data/raw if it doesn't exist
output_dir = os.path.join(BASE_DIR, "data", "raw")
os.makedirs(output_dir, exist_ok=True)

# Save CSV
output_file = os.path.join(output_dir, "organizations.csv")
organizations_df.to_csv(output_file, index=False)

print(f"✅ File saved at: {output_file}")

print("✅ organizations.csv created successfully!")

print(organizations_df.head())