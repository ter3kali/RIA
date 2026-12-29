import os

os.makedirs("plugins", exist_ok=True)

plugins = [f for f in os.listdir("plugins") if f.endswith(".py")]

