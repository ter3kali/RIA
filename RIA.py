"""
RIA  Continuation After EMLII
Redesigned EMLII-Intelligence Assistant
"""

import engine, time, hashlib


"""Color Codes"""
Red = "\033[1;31m"
orange = "\033[1;33m"
green = "\033[1;32m"
yellow = "\033[1;33m"
ash = "\033[1;30m"
bold = "\033[1m"
light_blue = "\033[1;34m"
purple = "\033[1;35m"
end = "\033[0m"


def print_response(response):
    #print("AI: ", end="", flush=True)
    for char in response:
        print(char, end="", flush=True)
        time.sleep(0.1)
    print("\n")

engine.show_models()