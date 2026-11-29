
import random


def chatbot_response(user_input):
    message = user_input.lower().strip()

    if message in ["hello", "hi", "hey", "hey there"]:
        return random.choice([
            "Hey! How's it going?",
            "Hi! Nice to chat with you.",
            "Hello! What's up?"
        ])

    elif "how are you" in message:
        return random.choice([
            "I'm doing pretty good, thanks for asking!",
            "All good here. How about you?",
            "I'm fine! Hope you're doing well too."
        ])

    elif "your name" in message or "who are you" in message:
        return "I'm a simple chatbot. You can call me ChatBot!"

    elif "what are you doing" in message:
        return "Just waiting here to chat with you."

    elif "thank" in message:
        return random.choice([
            "You're welcome!",
            "No problem at all.",
            "Anytime!"
        ])

    elif "good morning" in message:
        return "Good morning! Hope you have a nice day."

    elif "good afternoon" in message:
        return "Good afternoon! How's your day going?"

    elif "good evening" in message:
        return "Good evening! Nice to hear from you."

    elif "bored" in message:
        return "Want to talk for a bit? Maybe tell me how your day went."

    elif "happy" in message:
        return "That's great! It's always nice to hear some good news."

    elif "sad" in message or "not good" in message:
        return "Oh, sorry to hear that. I hope things get better soon."

    elif "help" in message:
        return "You can say hello, ask how I'm doing, tell me you're bored, or ask my name. Type 'bye' when you want to leave."

    elif message in ["bye", "goodbye", "exit", "quit"]:
        return "Bye! Take care and have a good day."

    else:
        return random.choice([
            "I haven't learned how to respond to that yet.",
            "Hmm, I'm not sure what you mean. Want to try saying it another way?",
            "I don't know much about that, but I'm here to chat."
        ])


def main():
    print("Hey! I'm a simple chatbot.")
    print("You can chat with me. Type 'help' if you need ideas.")
    print("Type 'bye' to end the conversation.\n")

    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print("Bot:", response)

        if user_input.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
            break


if __name__ == "__main__":
    main()
