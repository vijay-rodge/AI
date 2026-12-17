
# Assignment 4: Simple Chatbot using Rules and Pattern Matching

def chatbot(message):
    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! How can I help you?"

    elif "name" in message:
        return "I am a simple Python chatbot."

    elif "how are you" in message:
        return "I am fine. What about you?"

    elif "college" in message:
        return "College is a place for learning."

    elif "python" in message:
        return "Python is a popular programming language."

    elif "bye" in message:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand."


print("Chatbot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ")

    response = chatbot(user)
    print("Chatbot:", response)

    if "bye" in user.lower():
        break
