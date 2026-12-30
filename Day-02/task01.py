tickets = [
    {
        "id": 101,
        "message": "I cannot access my account."
    },
    {
        "id": 102,
        "message": "My payment was deducted twice."
    },
    {
        "id": 103,
        "message": "The application crashes when I upload a file."
    },
    {
        "id": 104,
        "message": "Please introduce a dark mode option."
    },
    {
        "id": 105,
        "message": "I want to stop my subscription."
    }
]

print("\n***** CUSTOMER SUPPORT TICKETS *****\n")

for ticket in tickets:
    print("Ticket ID :", ticket["id"])
    print("Description:", ticket["message"])
    print("-----------------------------------")

print("\nTotal tickets created:", len(tickets))