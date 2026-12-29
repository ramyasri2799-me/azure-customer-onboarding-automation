
import json
from pathlib import Path

# Locate project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define file paths
PAYLOAD_FILE = BASE_DIR / "payloads" / "customer-payload.json"
REGISTRY_FILE = BASE_DIR / "data" / "customer-registry.json"


def check_customer():

    # Read customer onboarding payload
    with open(PAYLOAD_FILE, "r") as file:
        payload = json.load(file)

    # Read existing customer registry
    with open(REGISTRY_FILE, "r") as file:
        registry = json.load(file)

    # Get customer ID from payload
    customer_id = payload["customer_id"]

    # Check whether customer already exists
    existing_customers = registry["customers"]

    for customer in existing_customers:
        if customer["customer_id"] == customer_id:
            print(f"Customer {customer_id} already exists.")
            raise SystemExit(1)

    print(f"Customer {customer_id} is new. Proceed with onboarding.")
    return True


if __name__ == "__main__":
    check_customer()
