# Day 02 - Task 03
# JSON Response Template and Validation

import json

# Support ticket details
ticket = {
    "ticket_id": 101,
    "message": "I was charged twice for my subscription.",
    "category": "Billing",
    "priority": "High",
    "status": "Open"
}

# Convert dictionary into JSON format
json_response = json.dumps(ticket, indent=4)

print("JSON RESPONSE:")
print(json_response)

# Validate JSON response
try:
    data = json.loads(json_response)

    required_fields = [
        "ticket_id",
        "message",
        "category",
        "priority",
        "status"
    ]

    if all(field in data for field in required_fields):
        print("\nJSON Validation: SUCCESS")
        print("All required fields are present.")
    else:
        print("\nJSON Validation: FAILED")

except json.JSONDecodeError:
    print("Invalid JSON format")