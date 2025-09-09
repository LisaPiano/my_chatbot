def chatbot_response(user_input):
    user_input = user_input.lower()
    if "hello" in user_input or "hi" in user_input:
        return "Hello there! How can I help you today?"
    elif "bye" in user_input:
        return "Goodbye! If you really want to exit, please type exit." 
    elif "how are you" in user_input:
        return "I'm just a bot, but thanks for asking!"
    elif "help" in user_input:
        return "I'm not sure how to respond to that."

    

# Main loop
print("Welcome to HelloBot! Type 'bye' to exit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("HelloBot: Goodbye!")
        break
    response = chatbot_response(user_input)
    print("HelloBot:", response)
