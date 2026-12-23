"""
RIA  Continuation After EMLII
Redesigned EMLII-Intelligence Assistant
"""

import engine, time, hashlib, json
from getpass import getpass

"""Color Codes"""
red = "\033[1;31m"
orange = "\033[1;33m"
green = "\033[1;32m"
yellow = "\033[1;33m"
ash = "\033[1;30m"
bold = "\033[1m"
light_blue = "\033[1;34m"
purple = "\033[1;35m"
end = "\033[0m"

try:
    with open("config.json") as f:
        config = json.load(f)
except FileNotFoundError:
    config = {"default_model": 3}
    with open("config.json", "w") as f:
        json.dump(config, f)

try:
    Default_model = config.get("default_model", 3)
except NameError:
    print(f"{red}Error occurred while loading default model. Switching to default model 3.{end}")
    Default_model = 3

def print_response(response):
    #print("AI: ", end="", flush=True)
    for char in response:
        print(char, end="", flush=True)
        time.sleep(0.1)
    print("\n")

try:
    with open("password.txt") as f:
        stored_password = f.read()
except FileNotFoundError:
    stored_password = None

if stored_password is None:
    print_response(f"{bold}{light_blue}Welcome to RIA - Redesigned EMLII-Intelligence Assistant{end}")
    password = getpass("Set a new password: ")
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    with open("password.txt", "w") as f:
        f.write(hashed_password)
    print_response(f"{green}Password set successfully. Please restart the program.{end}")
    exit()

def chat_with_model(chat, model_number):
    if model_number > 0:
        pass
    else:
        return 'Invalid model number. Please enter a positive integer.'
    response = engine.use_model(chat, model_number)
    print_response(response)

def change_default_model(new_model_number):
    global Default_model
    Default_model = new_model_number
    config["default_model"] = new_model_number
    with open("config.json", "w") as f:
        json.dump(config, f)
    print_response(f"{green}Default model changed to Model_{new_model_number}.{end}")

def login():
    print_response(f"{bold}{light_blue}Welcome to RIA - Redesigned EMLII-Intelligence Assistant{end}")
    username = input("\nEnter your username: ")
    password = getpass("Enter your password: ")
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    # Here you can implement your authentication logic
    if hashed_password == stored_password:
        val = True
        user = username
        user_val = []
        user_val.append(val)
        user_val.append(user)
        return user_val
    else:
        return [False]

def change_password():
    new_password = getpass("Enter your new password: ")
    hashed_new_password = hashlib.sha256(new_password.encode()).hexdigest()
    with open("password.txt", "w") as f:
        f.write(hashed_new_password)
    print_response(f"{green}Password changed successfully.{end}")

def main(login_successful):
    while True:
        if login_successful[0] == True:
            user = login_successful[1]
            print_response(f"\n{green}[ Login successful! ]{end}")
            options = input(f"\n{bold}{'-'*50}\n1. Change Default Model\n2. Start Chatting\n3. Change Password\n4. Exit\n{'-'*50}\n\n{user}> ")
            if options == "1":
                new_model_number = int(input("Enter the new default model number: "))
                change_default_model(new_model_number)
            elif options == "2":
                while True:
                    chat = input(f"\n{user}> ")
                    if chat.lower() == "exit" or chat.lower() == "quit" or chat.lower() == "q":
                        print_response(f"{green}Exiting the chat. Goodbye!{end}")
                        break
                    elif chat.lower() == "change model" or chat.lower() == "cm":
                        new_model_number = int(input("Enter the new model number: "))
                        change_default_model(new_model_number)
                    else:
                        chat_with_model(chat, Default_model)
            elif options == "3":
                change_password()
            elif options == "4":
                print_response(f"{green}Exiting the program. Goodbye!{end}")
                exit()
            else:
                print_response(f"{red}Invalid option. Please try again.{end}")
        else:
            print_response(f"{red}Login failed. Please try again.{end}")
            login_successful = login()

login_successful = login()
main(login_successful)