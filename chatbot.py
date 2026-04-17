import random

chat_history = []

# Knowledge base
knowledge = {
    "ai": "AI means Artificial Intelligence.",
    "python": "Python is a programming language.",
    "chatbot": "A chatbot is a program that talks with users."
}

def chatbot():
    print("🤖 Chatbot started (type 'bye' to exit)\n")

    while True:
        user = input("You: ")
        chat_history.append("You: " + user)

        text = user.lower()

        # Exit
        if text == "bye":
            reply = "Goodbye!"

        # Greeting intent
        elif any(word in text for word in ["hello", "hi", "hey"]):
            reply = random.choice(["Hello", "Hi there"])

        # Help intent
        elif "help" in text:
            reply = "Ask me about AI, Python or chatbot."

        # Small talk
        elif "how are you" in text:
            reply = random.choice(["I'm fine", "Doing great"])

        # Knowledge base
        elif text in knowledge:
            reply = knowledge[text]

        # Default
        else:
            reply = "Sorry, I don't understand"

        print("Bot:", reply)
        chat_history.append("Bot: " + reply)

        if text == "bye":
            break


def save_chat():
    with open(r"C:/Users/USER/Desktop/VS_Code_Programs/AI_Tasks/chat_log.txt", "w", encoding="utf-8") as f:
        for line in chat_history:
            f.write(line + "\n")

    print("📁 Chat saved in chat_log.txt")


# Run
chatbot()
save_chat()