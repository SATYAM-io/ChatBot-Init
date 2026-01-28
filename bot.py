from responses import get_response


print("ChatBot Started")
user_name = None
waiting_for_name = False

while True:
    user_input = input("You: ")

    if user_input.lower() == "bye":
        print("Bot: GoodyBye!")
        break

    if user_name is None and not waiting_for_name:
        print("Bot: What's your name? ")
        waiting_for_name = True
        continue

    if waiting_for_name:
        user_name = user_input.strip().title()
        waiting_for_name = False
        print(f"Bot: Nice to meet you , {user_name}")
        continue

    response = get_response(user_input, user_name)

    if response == "__CHANGE_NAME__":
        print("Bot: What should I call You then? ")
        waiting_for_name = True
        continue

    print("Bot: ", response)

    