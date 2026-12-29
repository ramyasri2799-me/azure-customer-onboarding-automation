# import json
# from pathlib import Path

# # Read customer payload
# with open(Path("C:/Repo/azure-customer-onboarding-automation/payloads/customer-payload.json"), "r") as file:
#     customer = json.load(file)

# # Display customer details
# print("---------------------------")
# print("Customer Onboarding Request")
# print("---------------------------")

# print("Customer ID:", customer["customer_id"])
# print("Customer Name:", customer["customer_name"])
# print("Environment:", customer["environment"])
# print("Azure Region:", customer["region"])

#print("Payload received successfully!")
# --------------------------------------------------------------------------------------

#------------------Phase 2: Validate the payload--------------------------------


import json
import sys
from pathlib import Path

# Locate customer payload
BASE_DIR = Path(__file__).resolve().parent.parent
PAYLOAD_PATH = BASE_DIR / "payloads" / "customer-payload.json"

# Allowed environments
VALID_ENVIRONMENTS = ["staging", "production"]

# Allowed Azure regions for this project
VALID_REGIONS = [
    "centralindia",
    "southindia",
    "eastus",
    "westus"
]

# Mandatory customer parameters
REQUIRED_FIELDS = [
    "customer_id",
    "customer_name",
    "environment",
    "region",
    "resource_group",
    "storage_account",
    "enable_monitoring"
]


def validate_payload():

    try:
        # Read JSON payload
        with open(PAYLOAD_PATH, "r") as file:
            customer = json.load(file)

        print("Customer Onboarding Request")
        print("---------------------------")

        # Check whether payload is a JSON object
        if not isinstance(customer, dict):
            print("Validation failed: Payload must be a JSON object.")
            return False

        errors = []

        # Validate mandatory parameters
        for field in REQUIRED_FIELDS:

            if field not in customer:
                errors.append(f"Missing parameter: {field}")

            elif field != "enable_monitoring":

                if not isinstance(customer[field], str) or not customer[field].strip():
                    errors.append(f"Invalid or empty parameter: {field}")

        # Validate environment
        environment = customer.get("environment")

        if isinstance(environment, str):
            if environment not in VALID_ENVIRONMENTS:
                errors.append("Invalid environment. Use staging or production.")

        # Validate Azure region
        region = customer.get("region")

        if isinstance(region, str):
            if region not in VALID_REGIONS:
                errors.append("Invalid Azure region.")

        # Validate monitoring parameter
        if "enable_monitoring" in customer:
            if not isinstance(customer["enable_monitoring"], bool):
                errors.append("enable_monitoring must be true or false.")

        # Display validation results
        if errors:

            print("\nPayload validation failed!")

            for error in errors:
                print("-", error)

            return False

        print("\nPayload validation successful!")

        print("Customer ID:", customer["customer_id"])
        print("Customer Name:", customer["customer_name"])
        print("Environment:", customer["environment"])
        print("Azure Region:", customer["region"])

        print("\nCustomer payload is ready for onboarding.")

        return True

    except FileNotFoundError:
        print("Error: Customer payload file not found.")
        return False

    except json.JSONDecodeError:
        print("Error: Invalid JSON format.")
        return False

    except OSError as error:
        print("File access error:", error)
        return False


if __name__ == "__main__":

    success = validate_payload()

    if not success:
        sys.exit(1)
