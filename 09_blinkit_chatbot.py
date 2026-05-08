# Problem Statement:
# Develop an elementary chatbot for Blinkit application.

print("Welcome to Blinkit Chatbot")

while True:

    user = input("You: ").lower()

    if "order" in user:
        print("Bot: Order arriving in 10 minutes.")

    elif "milk" in user:
        print("Bot: Milk available.")

    elif "bye" in user:
        print("Bot: Thank you.")
        break

    else:
        print("Bot: Invalid query.")
