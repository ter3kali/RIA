"""
RIA  Continuation After EMLII
Redesigned EMLII-Intelligence Assistant
"""

import engine, time, json, os, bcrypt, plugin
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

os.system("mode con: cols=40 lines=30")

"""Load Default Model"""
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

"""Utility Functions(Setting terminal size )"""
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear') # Clear the terminal screen based on the operating system

"""Chat Functions (Thinking Animation and Response Printing)"""
def thinking_animation(duration=2):
    animation = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    end_time = time.time() + duration
    while time.time() < end_time: # Loop until the specified duration has passed
        for frame in animation:
            print(f"\r{ash}thinking... {frame}{end}", end="", flush=True)
            time.sleep(0.1)
    print("\r\033[K", end="", flush=True)  # Clear the line after animation

"""Response Printing Function"""
def print_response(response):
    #print("AI: ", end="", flush=True)
    for char in response:
        print(char, end="", flush=True)
        time.sleep(0.03)
    #print("\n")

"""Terminal Design"""
WIDTH = 40

def show_banner():
    logo = [
        "██████╗ ██╗ █████╗ ██████╗",
        "██╔══██╗██║██╔══██╗╚════██╗",
        "██████╔╝██║███████║ █████╔╝",
        "██╔══██╗██║██╔══██║██╔═══╝",
        "██║  ██║██║██║  ██║███████╗",
        "╚═╝  ╚═╝╚═╝╚═╝  ╚═╝╚══════╝",
    ]
    print()
    for line in logo:
        print(f"{light_blue}{line.center(WIDTH)}{end}")
    print_response(f"{ash}{'─' * WIDTH}{end}\n")
    print_response(f"{bold}{'Redesigned EMLII-Intelligence Assistant'.center(WIDTH)}{end}\n")
    print_response(f"{ash}{'─' * WIDTH}{end}\n")

"""Show Box for Menu Options"""
def show_box(title, lines):
    clear_screen()
    inner = WIDTH - 2
    print_response(f"\n\n{purple}╭{'─' * inner}╮{end}\n")
    print_response(f"{purple}│{end}{bold}{title.center(inner)}{end}{purple}│{end}\n")
    print_response(f"{purple}├{'─' * inner}┤{end}\n")
    for line in lines:
        print_response(f"{purple}│{end}  {line.ljust(inner - 2)}{purple}│{end}\n")
    print_response(f"{purple}╰{'─' * inner}╯{end}\n")

"""Show Status Messages for Success or Error"""
def status(message, color, icon):
    print_response(f"\n{color}{icon} {message}{end}\n")

"""Prompt Function for User Input"""
def prompt(user):
    return f"\n{light_blue}{user}{end} {light_blue}❯{end} "


"""Check for Password File and Handle Password Setting"""
try:
    with open("password.txt") as f:
        stored_password = f.read()
except FileNotFoundError:
    stored_password = 'NO_PASSWORD'

if stored_password is 'NO_PASSWORD':
    show_banner()
    password = getpass(f"\n{light_blue}Set a new password ❯{end} ")
    hashed_password = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode()
    with open("password.txt", "w") as f:
        f.write(hashed_password)
    status("Password set. Restarting...", green, "✔")
    exit()


"""Chatting and Model Management Functions"""
def chat_with_model(chat, model_number):
    if model_number > 0:
        pass
    else:
        return 'Invalid model number. Please enter a positive integer.'
    print(" ")
    thinking_animation()
    response = engine.use_model(chat, model_number)
    print(f"\r\033[K\n{purple}{bold}RIA ❯{end} ", end="")
    print_response(response)

"""Change Default Model Function"""
def change_default_model(new_model_number):
    global Default_model
    Default_model = new_model_number
    config["default_model"] = new_model_number
    with open("config.json", "w") as f:
        json.dump(config, f)
    status(f"Default model changed to Model_{new_model_number}.", green, "✔")

"""Install Model Function"""
def install(model_name):
    result = engine.install_model(model_name)
    status(result, green if "successfully" in result else red, "✔" if "successfully" in result else "✘")

def list_available_plugins():
    plugins = plugin.list_plugins()
    if plugins:
        status(f"Available Plugins: {', '.join(plugins)}", green, "✔")
    else:
        status("No plugins available.", red, "✘")

"""User Authentication Functions"""
def login():
    show_banner()
    username = input(f"\n{light_blue}Username ❯{end} ")
    password = getpass(f"{light_blue}Password ❯{end} ")
    hashed_password = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode()
    # Here you can implement your authentication logic
    if bcrypt.checkpw(password.encode("utf-8"), stored_password.encode("utf-8")):
        val = True
        user = username
        user_val = []
        user_val.append(val)
        user_val.append(user)
        return user_val
    else:
        return [False]

"""Change Password Function"""
def change_password():
    new_password = getpass(f"\n{light_blue}New password ❯{end} ")
    hashed_new_password = bcrypt.hashpw(new_password.encode("utf-8"), bcrypt.gensalt()).decode()
    with open("password.txt", "w") as f:
        f.write(hashed_new_password)
    status("Password changed successfully.", green, "✔")


"""Main Function to Handle User Interaction and Menu Navigation"""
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
                "[5]  Install model",
                "[6]  Plugin options",
                "[7]  Exit",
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
                show_box("Models", engine.show_models())
            elif options == "5":
                model_name = input(f"\n{yellow}Model name to install ❯{end} ")
                install(model_name)
            elif options == "6":
                show_box("Plugins", [
                    "[1] List Available Plugins",
                    "[2] Plugin Properties",
                    "[3] Execute Plugin"
                ])
                plugin_options = input(prompt(user))
                if plugin_options == '1':
                    show_box("Available_Plugins", list_available_plugins())
                elif plugin_options == '2':
                    show_box("Available_Plugins", list_available_plugins())
                    selected_plugin = input("Enter Plugin name: ").lower()
                    plugin.plugin_properties(selected_plugin)
                elif plugin_options == '3':
                    plugin_name = input("Enter plugin name: ").lower()
                    command = input("Enter Plugin Command: ").lower()
                    function_argument = input("Enter the command argument: ")
                    plugin.execute_plugin_command(plugin_name, command, function_argument)
            elif options == "7":
                status("Goodbye!", green, "✔")
                exit()
            else:
                status("Invalid option. Please try again.", red, "✘")
        else:
            status("Login failed. Please try again.", red, "✘")
            login_successful = login()

clear_screen()
login_successful = login()
main(login_successful)