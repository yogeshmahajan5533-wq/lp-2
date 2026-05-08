# Problem Statement:
# Develop an elementary chatbot for RED BUS application.

print("Welcome to RED BUS Chatbot")

while True:

    user = input("You: ").lower()

    if "ticket" in user:
        print("Bot: Tickets available.")

    elif "price" in user:
        print("Bot: Ticket starts from Rs 500.")

    elif "bye" in user:
        print("Bot: Thank you.")
        break

    else:
        print("Bot: Invalid query.")
