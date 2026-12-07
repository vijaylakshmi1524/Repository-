# Day 02 - Task 01
# Support Ticket Classification

tickets = [
    "I was charged twice for my subscription.",
    "My application keeps crashing.",
    "I cannot log in to my account.",
    "My order has not been delivered yet.",
    "I want to know more about your services."
]

categories = ["Billing", "Technical", "Account", "Delivery", "General"]

print("SUPPORT TICKET CLASSIFICATION")
print("--------------------------------")

for i in range(len(tickets)):
    print("\nTicket:", tickets[i])
    print("Category:", categories[i])