import llm
import json

ai = llm.get_model("groq/openai/gpt-oss-120b")

requests = [
    "I cannot login to my account",
    "I was charged twice",
    "App crashes when uploading a file",
    "Please add dark mode",
    "I want to cancel my subscription"
]

prompt = """
You are a customer support assistant.

Classify the customer message into one of these categories:
Account Access, Billing, Technical Issue,
Feature Request, Cancellation.

Return a valid JSON object with these fields:
ticket_id, message, category, priority, status.

Use High, Medium or Low for priority.
Use Open for status.

Return only JSON without markdown.
"""

valid_count = 0

print("\n========== JSON TICKET PROCESSING ==========\n")

for index, message in enumerate(requests, start=1):

    result = ai.prompt(
        prompt + f"\nTicket ID: {index}\nMessage: {message}"
    ).text().strip()

    try:
        data = json.loads(result)

        required_fields = [
            "ticket_id",
            "message",
            "category",
            "priority",
            "status"
        ]

        if all(field in data for field in required_fields):
            valid_count += 1
            print(f"Ticket {index}: VALID JSON")
            print(json.dumps(data, indent=4))
        else:
            print(f"Ticket {index}: MISSING FIELDS")

    except json.JSONDecodeError:
        print(f"Ticket {index}: INVALID JSON")

    print("-" * 45)

print("\n========== VALIDATION SUMMARY ==========")
print("Total tickets:", len(requests))
print("Valid JSON responses:", valid_count)
print("Invalid responses:", len(requests) - valid_count)