import llm

model = llm.get_model("groq/openai/gpt-oss-120b")

tickets = [
    "I cannot login to my account",
    "I was charged twice",
    "App crashes when uploading a file",
    "Please add dark mode",
    "I want to cancel my subscription"
]

categories = """
Account Access
Billing
Technical Issue
Feature Request
Cancellation
"""

for ticket in tickets:
    prompt = f"""
    Classify the following support ticket.

    Available categories:
    {categories}

    Ticket: {ticket}

    Return only the category name.
    """

    response = model.prompt(prompt)

    print("Ticket:", ticket)
    print("Prediction:", response.text().strip())
    print("-" * 40)