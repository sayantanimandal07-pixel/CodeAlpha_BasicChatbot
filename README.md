# Basic Chatbot | Python

A simple interactive chatbot built using Python that responds to user messages through predefined rules. The project demonstrates fundamental programming concepts such as conditional statements, functions, loops, string manipulation, and user input/output.


## Overview

This chatbot allows users to have a basic text-based conversation through the terminal. It recognizes common greetings, simple questions, expressions of gratitude, and a few emotions. It also provides different responses for certain messages to make the conversation less repetitive.

The chatbot operates using predefined rules and does not require any external API, AI model, or internet connection.

## Features

- Responds to common greetings such as `hello`, `hi`, and `hey`
- Handles simple questions such as "How are you?" and "Who are you?"
- Responds to thank-you messages
- Recognizes time-based greetings such as good morning, afternoon, and evening
- Responds to basic emotions such as happy, sad, and bored
- Provides instructions through a help command
- Generates varied replies using Python's `random` module
- Supports multiple exit commands
- Maintains an interactive conversation until the user exits

## Technologies Used

- **Programming Language:** Python 3
- **Modules:** `random` (built-in Python module)
- **Concepts:** Functions, loops, conditional statements, lists, string methods, input/output

## Project Structure

```text
CodeAlpha_BasicChatbot/
│
├── Chatbot.py
└── README.md
```

## How It Works

The chatbot follows a simple conversation cycle:

1. Accepts a message from the user.
2. Converts the message to lowercase and removes unnecessary spaces.
3. Checks the message against predefined conditions.
4. Selects an appropriate response.
5. Displays the response in the terminal.
6. Repeats the process until the user exits.

For some messages, the chatbot selects a response randomly from a list of possible replies to make interactions more varied.

## Supported Messages

| User Message / Keyword | Example Response |
|---|---|
| Hello, Hi, Hey | Hey! How's it going? |
| How are you? | I'm doing pretty good, thanks for asking! |
| Your name / Who are you? | I'm a simple chatbot. You can call me ChatBot! |
| What are you doing? | Just waiting here to chat with you. |
| Thank you | You're welcome! |
| Good morning | Good morning! Hope you have a nice day. |
| Good afternoon | Good afternoon! How's your day going? |
| Good evening | Good evening! Nice to hear from you. |
| Bored | Want to talk for a bit? Maybe tell me how your day went. |
| Happy | That's great! It's always nice to hear some good news. |
| Sad / Not good | Oh, sorry to hear that. I hope things get better soon. |
| Help | Displays instructions and supported messages |
| Bye / Goodbye / Exit / Quit | Bye! Take care and have a good day. |

## Concepts Demonstrated

### 1. Conditional Statements
`if`, `elif`, and `else` are used to check the user's message and determine which response should be returned.

### 2. Functions
Functions divide the program into smaller, organized sections:
- `chatbot_response()` processes the input and generates a response.
- `main()` manages the conversation and program execution.

### 3. Loops
A `while` loop keeps the chatbot running, allowing the user to send multiple messages without restarting the program.

### 4. String Manipulation
The `lower()` and `strip()` methods help standardize user input, making message matching easier and more consistent.

### 5. Lists and Random Responses
Lists store multiple possible replies. The `random.choice()` function selects one response, adding some variation to the chatbot's conversations.

### 6. Input and Output
`input()` collects messages from the user, while `print()` displays chatbot responses and instructions.

## Sample Conversation

```text
Hey! I'm a simple chatbot.
You can chat with me. Type 'help' if you need ideas.
Type 'bye' to end the conversation.

You: hello
Bot: Hi! Nice to chat with you.

You: how are you?
Bot: I'm doing pretty good, thanks for asking!

You: I'm bored
Bot: Want to talk for a bit? Maybe tell me how your day went.

You: thank you
Bot: Anytime!

You: bye
Bot: Bye! Take care and have a good day.
```

## Installation & Execution

### Prerequisites
- Python 3.x installed on your system

### Steps

1. Clone the repository:

   ```bash
   git clone https://github.com/your-username/BasicChatbot.git
   ```

2. Navigate to the project directory:

   ```bash
   cd CodeAlpha_BasicChatbot
   ```

3. Run the program:

   ```bash
   python Chatbot.py
   ```

   On some systems, use:

   ```bash
   python3 Chatbot.py
   ```

No additional packages are required.

## Limitations

- The chatbot follows predefined rules rather than understanding natural language.
- It responds only to keywords and phrases programmed into the code.
- It cannot learn from conversations or retain information between sessions.
- Unrecognized messages receive a fallback response.

## Future Improvements

- Add more conversation rules and response options.
- Improve keyword matching and message handling.
- Store responses in a dictionary for easier management.
- Add a graphical user interface.
- Extend the chatbot with NLP capabilities.

## Learning Outcome

This project provided practical experience with Python fundamentals, including functions, control flow, loops, string operations, lists, and interactive input/output. It also introduced the basic logic behind rule-based conversational systems.

---

*Developed as a beginner Python project to practice programming fundamentals and build a simple interactive chatbot.*
