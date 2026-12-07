# Day 02 - Task 04
# Prompt Evaluation and Limitation

import ollama

model = "smollm2:360m"

# Test tickets
tickets = [
    "I was charged twice for my subscription.",
    "My application keeps crashing.",
    "I cannot log in to my account.",
    "My order has not arrived."
]

categories = ["Billing", "Technical", "Account", "Delivery"]

correct = 0

print("SUPPORT TICKET CLASSIFICATION")
print("--------------------------------")

for i in range(len(tickets)):

    prompt = f"""
    Classify the following support ticket into one category:
    Billing, Technical, Account, Delivery, General.

    Ticket: {tickets[i]}

    Give only the category name.
    """

    response = ollama.generate(
        model=model,
        prompt=prompt
    )

    prediction = response["response"].strip()

    print("\nTicket:", tickets[i])
    print("Expected:", categories[i])
    print("Predicted:", prediction)

    if categories[i].lower() in prediction.lower():
        correct += 1

accuracy = (correct / len(tickets)) * 100

print("\n--------------------------------")
print("Correct Predictions:", correct)
print("Total Tickets:", len(tickets))
print("Accuracy:", accuracy, "%")

print("\nLimitation:")
print("Small AI models may produce incorrect or inconsistent classifications.")