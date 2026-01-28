import random
from nlp_utils import preprocess


greeting_responses = [
    "hello!",
    "hi there!",
    "hey! How can I help you?",
    "hey 👋🏻"
]

name_response = [
    "I'm your ChatBot",
    "You Can Call me PyBot"
]

GREETING_WORDS = ["hi", "hello", "hey"]
NAME_WORDS = ["name", "who"]
GOODBYE_WORDS = ["bye", "goodbye"]
THANKS_WORDS = ["thanks", "thank", "thx"]
CHANGE_NAME_WORDS = ["change", "update", "edit"]



def get_response(user_input, user_name):

    tokens = preprocess(user_input)

    # for greeting response::
    if any(word in tokens for word in GREETING_WORDS):
        greeting = random.choice(greeting_responses)

    # if "hi" in user_input:
    #     greeting = random.choice(greeting_responses)
        if user_name:
            return f"{greeting} {user_name}"
        return greeting
    
    
    
    # for thanks response::
    if any(word in tokens for word in THANKS_WORDS):
        return "You're Welcome!!"

    # for goodbye response::
    if any(word in tokens for word in GOODBYE_WORDS):
        return "Bye! Talk to you later"

    # if "change my name" in user_input or "my name is" in user_input:
    if "name" in tokens and any(word in tokens for word in CHANGE_NAME_WORDS):
        return "__CHANGE_NAME__"
    
    
    # elif "your name" in user_input:
    #     return random.choice(name_response)
    # for name response::
    if any(word in tokens for word in NAME_WORDS):
        return f"My name is PyBot"

    else: 
        return "I don't understand"
    
