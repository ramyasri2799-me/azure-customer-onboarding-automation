import json
from pathlib import Path

# Read customer payload
with open(Path("C:/Repo/azure-customer-onboarding-automation/payloads/customer-payload.json"), "r") as file:
    customer = json.load(file)

# Display customer details
print("---------------------------")
print("Customer Onboarding Request")
print("---------------------------")

print("Customer ID:", customer["customer_id"])
print("Customer Name:", customer["customer_name"])
print("Environment:", customer["environment"])
print("Azure Region:", customer["region"])

print("Payload received successfully!")