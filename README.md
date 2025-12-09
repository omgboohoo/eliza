# ELIZA - Python Console Chatbot

A Python implementation of the classic ELIZA chatbot, originally created by Joseph Weizenbaum in 1966. ELIZA simulates a Rogerian psychotherapist by using pattern matching and reflection to respond to user input.

## Features

- **Pattern Matching**: Recognizes common patterns in user input (e.g., "I am X", "I feel X", "My X")
- **Reflection**: Converts user statements into questions by reflecting pronouns
- **Contextual Responses**: Provides relevant responses based on matched patterns
- **Default Responses**: Falls back to generic responses when no pattern matches
- **Interactive Console Interface**: Simple, clean command-line interface

## Usage

Run the chatbot:

```bash
./run.sh
```

Type your thoughts and feelings, and ELIZA will respond in a therapeutic manner. Type `quit`, `exit`, or `bye` to end the conversation.

## Example Conversation

```
You: I am feeling sad
ELIZA: How do you feel about being feeling sad?

You: My mother always criticizes me
ELIZA: Tell me more about your mother.

You: I want to be happy
ELIZA: What would it mean if you got to be happy?

You: I think I'm depressed
ELIZA: Do you really think so?
```

## How It Works

ELIZA uses pattern matching with regular expressions to identify key phrases in user input. When a pattern is matched, it:

1. Extracts the relevant fragment
2. Reflects pronouns (e.g., "I" → "you", "my" → "your")
3. Selects a random response template
4. Formats the response with the reflected fragment

If no pattern matches, ELIZA responds with a generic default response.

## Requirements

- Python 3.6+

No external dependencies required - uses only Python standard library.

