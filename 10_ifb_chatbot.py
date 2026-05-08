# Problem Statement:
# Develop an elementary chatbot for IFB Washing Machine Service Centre.

print("Welcome to IFB Service Center")

while True:

    user = input("You: ").lower()

    if "service" in user:
        print("Bot: Service request registered.")

    elif "complaint" in user:
        print("Bot: Complaint noted.")

    elif "bye" in user:
        print("Bot: Thank you.")
        break

    else:
        print("Bot: Invalid query.")
