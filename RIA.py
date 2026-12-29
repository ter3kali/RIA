"""
RIA  Continuation After EMLII
Redesigned EMLII-Intelligence Assistant
"""

import engine, time, hashlib, json, os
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


set_terminal_size = lambda: os.system('mode con: cols=80 lines=25') if os.name == 'nt' else os.system('printf "\e[8;25;80t"')
set_terminal_size()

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

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_response(response):
    #print("AI: ", end="", flush=True)
    for char in response:
        print(char, end="", flush=True)
        time.sleep(0.1)
    #print("\n")

"""Terminal Design"""
WIDTH = 40

def show_banner():
    logo = [
        "██████╗ ██╗ █████╗ ",
        "██╔══██╗██║██╔══██╗",
        "██████╔╝██║███████║",
        "██╔══██╗██║██╔══██║",
        "██║  ██║██║██║  ██║",
        "╚═╝  ╚═╝╚═╝╚═╝  ╚═╝",
    ]
    print()
    for line in logo:
        print(f"{light_blue}{line.center(WIDTH)}{end}")
    print_response(f"{ash}{'─' * WIDTH}{end}\n")
    print_response(f"{bold}{'Redesigned EMLII-Intelligence Assistant'.center(WIDTH)}{end}\n")
    print_response(f"{ash}{'─' * WIDTH}{end}\n")

def show_box(title, lines):
    inner = WIDTH - 2
    print_response(f"\n\n{purple}╭{'─' * inner}╮{end}\n")
    print_response(f"{purple}│{end}{bold}{title.center(inner)}{end}{purple}│{end}\n")
    print_response(f"{purple}├{'─' * inner}┤{end}\n")
    for line in lines:
        print_response(f"{purple}│{end}  {line.ljust(inner - 2)}{purple}│{end}\n")
    print_response(f"{purple}╰{'─' * inner}╯{end}\n")

def status(message, color, icon):
    print_response(f"\n{color}{icon} {message}{end}\n")

def prompt(user):
    return f"\n{green}{user}{end} {light_blue}❯{end} "

try:
    with open("password.txt") as f:
        stored_password = f.read()
except FileNotFoundError:
    stored_password = None

if stored_password is None:
    show_banner()
    password = getpass(f"\n{light_blue}Set a new password ❯{end} ")
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    with open("password.txt", "w") as f:
        f.write(hashed_password)
    status("Password set. Please restart the program.", green, "✔")
    exit()

def chat_with_model(chat, model_number):
    if model_number > 0:
        pass
    else:
        return 'Invalid model number. Please enter a positive integer.'
    print(f"{ash}thinking...{end}", end="", flush=True)
    response = engine.use_model(chat, model_number)
    print(f"\r\033[K\n{purple}{bold}RIA ❯{end} ", end="")
    print_response(response)

def change_default_model(new_model_number):
    global Default_model
    Default_model = new_model_number
    config["default_model"] = new_model_number
    with open("config.json", "w") as f:
        json.dump(config, f)
    status(f"Default model changed to Model_{new_model_number}.", green, "✔")

def login():
    show_banner()
    username = input(f"\n{light_blue}Username ❯{end} ")
    password = getpass(f"{light_blue}Password ❯{end} ")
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
    new_password = getpass(f"\n{light_blue}New password ❯{end} ")
    hashed_new_password = hashlib.sha256(new_password.encode()).hexdigest()
    with open("password.txt", "w") as f:
        f.write(hashed_new_password)
    status("Password changed successfully.", green, "✔")

def main(login_successful):
    while True:
        if login_successful[0] == True:
            user = login_successful[1]
            status("Login successful!", green, "✔")
            show_box("MAIN MENU", [
                "[1]  Change default model",
                "[2]  Start chatting",
                "[3]  Change password",
                "[4]  Show available models",
                "[5]  Exit",
            ])
            options = input(prompt(user))
            if options == "1":
                new_model_number = int(input(f"\n{yellow}New default model number ❯{end} "))
                change_default_model(new_model_number)
            elif options == "2":
                show_box("CHAT", [
                    "cm  change model",
                    "q   back to menu",
                ])
                while True:
                    chat = input(prompt(user))
                    if chat.lower() == "exit" or chat.lower() == "quit" or chat.lower() == "q":
                        status("Leaving chat.", yellow, "←")
                        break
                    elif chat.lower() == "change model" or chat.lower() == "cm":
                        new_model_number = int(input(f"\n{yellow}New model number ❯{end} "))
                        change_default_model(new_model_number)
                    else:
                        chat_with_model(chat, Default_model)
            elif options == "3":
                change_password()
            elif options == "4":
                engine.show_models()
            elif options == "5":
                status("Goodbye!", green, "✔")
                exit()
            else:
                status("Invalid option. Please try again.", red, "✘")
        else:
            status("Login failed. Please try again.", red, "✘")
            login_successful = login()

print("\033[2J\033[H", end="")
clear_screen()
login_successful = login()
main(login_successful)