# chatbot/chatbot_core.py

def get_bot_response(message):
    message = message.lower()
    if "hello" in message:
        return "Hi there! How can I help you today?"
    elif "help" in message:
        return "Sure, I'm here to assist you. What do you need help with?"
    else:
        return "Sorry, I didn't understand that. Can you rephrase?"
