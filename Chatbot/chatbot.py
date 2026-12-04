
import json
import re

print("=" * 45)
print("WELCOME TO CUSTOMER SUPPORT CHATBOT")
print("=" * 45)

try:
    with open("sample_faq.json", "r") as file:
        faq_data = json.load(file)

    print("FAQ dataset loaded successfully!")

except (FileNotFoundError, json.JSONDecodeError) as e:
    print("Error loading FAQ dataset:", e)
    exit()

print("\nHow can I help you today?")
print("Type 'bye', 'exit', or 'quit' to end the chat.")

while True:
    user_input = input("\nYou: ").lower().strip()

    if not user_input:
        print("Bot: Please enter a message.")
        continue

    # Exit commands
    if re.search(r"\b(bye|exit|quit)\b", user_input):
        print("Bot: Thank you for contacting customer support. Goodbye!")
        break

    # Greeting detection
    elif any(re.search(r"\b" + re.escape(greeting) + r"\b", user_input)
             for greeting in faq_data["greetings"]):
        print("Bot: Hello! Welcome to customer support.")
        continue

    # FAQ keyword matching
    found = False

    user_words = set(re.findall(r"\b\w+\b", user_input))

    for faq in faq_data["faqs"]:
        question_words = set(
            re.findall(r"\b\w+\b", faq["question"].lower())
        )

        common_words = user_words.intersection(question_words)

        if len(common_words) >= 3:
            print("Bot:", faq["answer"])
            found = True
            break

    # Fallback response
    if not found:
        print("Bot: Sorry, I don't understand your question.")
        print("Bot: Please ask about business hours, project submission, or certificates.")

