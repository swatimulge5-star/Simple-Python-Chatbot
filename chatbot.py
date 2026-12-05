# AI-Based Simple Chatbot Using Python

def chatbot_response(user_input):

    user_input = user_input.lower().strip()

    if user_input in ["hi", "hello", "hey"]:
        return "Hello! How are you?"

    elif "how are you" in user_input:
        return "I am fine! Thank you for asking."

    elif "your name" in user_input:
        return "I am your Python Chatbot."

    elif "what can you do" in user_input:
        return "I can answer simple questions and chat with you."

    elif "python" in user_input:
        return "Python is a popular programming language."

    elif "thank" in user_input:
        return "You're welcome!"

    elif "bye" in user_input:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand that. Please ask something else."


# Main Program

print("================================")
print("       WELCOME TO AI CHATBOT")
print("================================")

name = input("Please enter your name: ")

print(f"Chatbot: Hello {name}! How can I help you?")

while True:

    user_message = input("You: ").strip()

    if user_message.lower() == "exit":
        print("Chatbot: Goodbye! Have a nice day.")
        break

    elif user_message == "":
        print("Chatbot: Please enter something.")

    else:
        response = chatbot_response(user_message)
        print("Chatbot:", response)