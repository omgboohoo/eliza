#!/usr/bin/env python3
"""
ELIZA - A Python implementation of the classic ELIZA chatbot
Based on Joseph Weizenbaum's original 1966 program
"""

import re
import random
import sys


class Eliza:
    def __init__(self):
        # Pattern-response pairs with reflection rules
        self.patterns = [
            # Reflections - convert "I am X" to "you are X"
            (r'\bI am (.+)\b', [
                "How do you feel about being {0}?",
                "Why are you {0}?",
                "How long have you been {0}?",
                "Do you enjoy being {0}?"
            ]),
            (r'\bI\'m (.+)\b', [
                "How do you feel about being {0}?",
                "Why are you {0}?",
                "Do you think it's important that you're {0}?"
            ]),
            (r'\bI feel (.+)\b', [
                "Tell me more about these feelings.",
                "Do you often feel {0}?",
                "When do you usually feel {0}?",
                "What makes you feel {0}?"
            ]),
            (r'\bI (.+) you\b', [
                "Perhaps in your fantasies we {0} each other.",
                "Do you wish to {0} me?",
                "You seem to need to {0} me.",
                "What makes you think I {0} you?"
            ]),
            (r'\bI (.+)\b', [
                "You say you {0}.",
                "Can you elaborate on that?",
                "Why do you {0}?",
                "That's quite interesting."
            ]),
            (r'\bmy (.+)\b', [
                "Tell me more about your {0}.",
                "How do you feel about your {0}?",
                "Do you like your {0}?",
                "What about your {0}?"
            ]),
            (r'\byou (.+)\b', [
                "Why do you think I {0}?",
                "You seem uncertain about whether I {0}.",
                "What makes you think I {0}?",
                "Perhaps I {0} in your fantasies."
            ]),
            (r'\bI want (.+)\b', [
                "What would it mean if you got {0}?",
                "Why do you want {0}?",
                "What would you do if you got {0}?",
                "If you got {0}, then what would you do?"
            ]),
            (r'\bI need (.+)\b', [
                "Why do you need {0}?",
                "Would it really help you to get {0}?",
                "Are you sure you need {0}?"
            ]),
            (r'\bI can\'?t (.+)\b', [
                "How do you know you can't {0}?",
                "Have you tried?",
                "Perhaps you could {0} if you really tried.",
                "What would make it possible for you to {0}?"
            ]),
            (r'\bI don\'?t (.+)\b', [
                "Don't you really {0}?",
                "Why don't you {0}?",
                "Do you want to {0}?"
            ]),
            (r'\bI\'?m (.+)\b', [
                "Why are you {0}?",
                "How long have you been {0}?",
                "Do you enjoy being {0}?"
            ]),
            (r'\bI think (.+)\b', [
                "Do you really think so?",
                "But you're not sure {0}?",
                "Do you doubt that {0}?"
            ]),
            (r'\bI remember (.+)\b', [
                "Do you often think of {0}?",
                "Does thinking of {0} bring anything else to mind?",
                "What else do you remember?",
                "Why do you remember {0} just now?"
            ]),
            (r'\bI\'?m (.+)ing\b', [
                "Why are you {0}ing?",
                "How long have you been {0}ing?",
                "What makes you {0}?"
            ]),
            (r'\b(.+) always (.+)\b', [
                "Can you think of a specific example?",
                "When?",
                "What incident are you thinking of?",
                "Really, always?"
            ]),
            (r'\b(.+) everyone (.+)\b', [
                "Really, everyone?",
                "Surely not everyone.",
                "Can you think of anyone in particular?",
                "Who, for example?"
            ]),
            (r'\b(.+) everything (.+)\b', [
                "Really, everything?",
                "Can you be more specific?",
                "What in particular are you thinking of?"
            ]),
            (r'\b(.+) because (.+)\b', [
                "Is that the real reason?",
                "Don't any other reasons come to mind?",
                "Does that reason seem to explain anything else?",
                "What other reasons might there be?"
            ]),
            (r'\b(.+) sorry (.+)\b', [
                "Please don't apologize.",
                "Apologies are not necessary.",
                "What feelings do you have when you apologize?"
            ]),
            (r'\b(.+) dream (.+)\b', [
                "What does that dream suggest to you?",
                "Do you dream often?",
                "What persons appear in your dreams?",
                "Don't you believe that dream has something to do with your problem?"
            ]),
            (r'\b(.+) mother (.+)\b', [
                "Tell me more about your family.",
                "How do you feel about your mother?",
                "How do you get along with your mother?",
                "What else comes to mind when you think of your mother?"
            ]),
            (r'\b(.+) father (.+)\b', [
                "Tell me more about your family.",
                "How do you feel about your father?",
                "How do you get along with your father?",
                "What else comes to mind when you think of your father?"
            ]),
            (r'\b(.+) family (.+)\b', [
                "Tell me more about your family.",
                "Who else in your family comes to mind?",
                "What does family mean to you?"
            ]),
        ]
        
        # Default responses when no pattern matches
        self.default_responses = [
            "I see.",
            "Tell me more.",
            "Go on.",
            "I understand.",
            "That's interesting. Can you elaborate?",
            "I'm listening.",
            "Please continue.",
            "What does that suggest to you?",
            "Do you feel strongly about that?",
            "Hmm.",
            "Can you tell me more about that?",
            "What makes you think that?",
            "How do you feel about that?",
            "Why do you say that?",
            "Can you give me an example?",
            "What do you think?",
            "Really?",
            "That's fascinating.",
            "I'm not sure I understand.",
            "Could you rephrase that?",
            "What do you mean by that?",
        ]
        
        # Reflection dictionary - words to swap
        self.reflections = {
            "am": "are",
            "was": "were",
            "i": "you",
            "i'd": "you would",
            "i've": "you have",
            "i'll": "you will",
            "my": "your",
            "me": "you",
            "myself": "yourself",
            "you": "I",
            "your": "my",
            "yourself": "myself",
            "yours": "mine",
        }
    
    def reflect(self, fragment):
        """Reflect pronouns in the fragment."""
        tokens = fragment.lower().split()
        for i, token in enumerate(tokens):
            if token in self.reflections:
                tokens[i] = self.reflections[token]
        return ' '.join(tokens)
    
    def analyze(self, statement):
        """Analyze the statement and return a response."""
        statement = statement.lower()
        
        # Check each pattern
        for pattern, responses in self.patterns:
            match = re.search(pattern, statement, re.IGNORECASE)
            if match:
                # Extract the matched group
                fragment = match.group(1) if match.groups() else match.group(0)
                
                # Reflect the fragment
                reflected = self.reflect(fragment)
                
                # Choose a random response template
                response = random.choice(responses)
                
                # Format the response
                try:
                    return response.format(reflected)
                except:
                    return response.format(fragment)
        
        # No pattern matched - return a default response
        return random.choice(self.default_responses)
    
    def greet(self):
        """Return a greeting."""
        greetings = [
            "Hello. How are you feeling today?",
            "Hi. What's on your mind today?",
            "Hello. I'm here to listen. Tell me what's troubling you.",
            "Hi. How do you feel today?",
            "Hello. What brings you here today?",
        ]
        return random.choice(greetings)
    
    def respond(self, user_input):
        """Process user input and return a response."""
        # Remove punctuation for processing (but keep it for display)
        cleaned = re.sub(r'[^\w\s]', '', user_input.lower())
        
        # Check for quit commands
        if cleaned in ['quit', 'exit', 'bye', 'goodbye']:
            return None
        
        # Analyze and respond
        return self.analyze(user_input)


def main():
    """Main function to run the ELIZA chatbot."""
    eliza = Eliza()
    
    print("=" * 60)
    print("ELIZA - A Rogerian Psychotherapist")
    print("=" * 60)
    print()
    print(eliza.greet())
    print()
    print("(Type 'quit' or 'exit' to end the conversation)")
    print("=" * 60)
    print()
    
    while True:
        try:
            # Get user input
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            # Get response
            response = eliza.respond(user_input)
            
            if response is None:
                # User wants to quit
                print("\nELIZA: Goodbye. It was nice talking to you.")
                break
            
            print(f"ELIZA: {response}")
            print()
            
        except KeyboardInterrupt:
            print("\n\nELIZA: Goodbye. It was nice talking to you.")
            break
        except EOFError:
            print("\n\nELIZA: Goodbye. It was nice talking to you.")
            break


if __name__ == "__main__":
    main()

