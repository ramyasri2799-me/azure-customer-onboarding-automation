# Azure-customer-onboarding-automation
Phase 1
___________________________________________________________ 
Automated customer onboarding and Azure infrastructure provisioning using Python and GitHub Actions

Project Overview

This project focuses on developing an automated customer onboarding solution using Python and JSON, with the goal of simplifying customer configuration processing and Azure infrastructure provisioning.

The solution uses a parameter-driven approach in which customer-specific details are provided through a JSON payload. Python automation is used to read and process the provided configuration.

1. Technology Used

   - Python

   - JSON

   - Git

   - GitHub

   - Visual Studio Code

2. Project Directory Structure

   Created the following directories to organize the project:

   payloads/ – Stores customer configuration payloads.

   scripts/ – Contains Python automation scripts.

   tests/ – Reserved for test cases.

   _______________________________________________________________________________________________________________________________________________________

   ## Phase 2: Python Payload Validation and Error Handling
__________________________________________________________________________________________________________________________________________________________
### Objective

Enhanced the initial Python automation script to validate customer onboarding requests before proceeding with infrastructure provisioning.

The validation mechanism ensures that mandatory customer parameters are provided, configuration values are valid, and invalid payloads are rejected with appropriate error messages.

### 1. Mandatory Parameter Validation

Implemented validation for all required customer configuration parameters.

The following fields are mandatory:

- Customer ID
- Customer Name
- Environment
- Azure Region
- Resource Group
- Storage Account
- Monitoring Configuration

The script identifies missing, empty, or invalid mandatory parameters and reports the corresponding validation errors.

### 2. Environment Validation

Implemented environment validation to ensure that customer onboarding requests use supported deployment environments.

**Supported environments:**
- Staging
- Production

Requests containing unsupported environment values are rejected.

### 3. Azure Region Validation

Implemented Azure region validation to ensure that customer configurations specify an approved deployment region.

**Currently supported regions:**
- Central India (`centralindia`)
- South India (`southindia`)
- East US (`eastus`)
- West US (`westus`)

Requests containing unsupported Azure regions are rejected.

### 4. Data Type Validation

Implemented data type validation for the monitoring configuration parameter.

- The `enable_monitoring` parameter accepts Boolean values (`true` or `false`).
- Invalid data types are identified and reported.

### 5. Error Handling and Exception Management

Implemented exception handling to manage common execution errors.

The script handles:

- Missing customer payload files.
- Invalid JSON formatting.
- File access errors.
- Unexpected execution errors.

Appropriate error messages are displayed when an exception occurs.

### 6. Validation Result and Exit Status

Implemented validation result handling to distinguish successful and unsuccessful customer onboarding requests.

- Valid payloads return a successful validation result.
- Invalid payloads display the identified validation errors.
- The script exits with status code `0` for successful validation and `1` for validation failure.

This exit status mechanism allows CI/CD tools such as GitHub Actions to identify failed validation steps.

### 7. Testing and Verification

Performed positive and negative testing to verify the validation functionality.

| Test Scenario | Expected Result | Status |
|---|---|---|
| Valid customer payload | Validation successful | Passed |
| Invalid environment | Validation failure | Passed |
| Missing customer ID | Validation failure | Passed |
| Invalid Azure region | Validation failure | Passed |
| Invalid JSON format | Appropriate error message | Tested through exception handling |
| Missing payload file | Appropriate error message | Tested through exception handling |
_______________________________________________________________________________________________________________________________________________________

The automation now verifies customer configuration details and rejects invalid onboarding requests before they proceed to the infrastructure provisioning stage.

   .github/workflows/ – Reserved for GitHub Actions workflows.
   

Customer validation step:
__________________________
In our customer onboarding automation, customer detection should identify whether a customer already exists before we proceed with onboarding.
Read customer payload

Create the customer registry

The registry will maintain a list of customers who have already been onboarded.

azure-customer-onboarding-automation/
│
├── data/
│   └── customer-registry.json
│
├── payloads/
│   └── customer-staging.json
│
├── scripts/
│   └── validate_payload.py
│
├── tests/
│
└── README.md

Main Purpose of registry file :

1. Read the customer ID from the payload.
2. Check whether that ID already exists in the customer registry.
3. If it exists, stop onboarding.
4. If it doesn't exist, proceed with onboarding.
5. After successful onboarding, automatically register the new customer.

_________________________________________________________________________________________________________________________________________________________







