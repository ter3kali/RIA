import os

os.makedirs("plugins", exist_ok=True)

plugins = [f for f in os.listdir("plugins") if f.endswith(".py")]

plugin_names = [os.path.splitext(f)[0] for f in plugins]

print(f"Available Plugins: {', '.join(plugin_names)}")

def import_plugin(plugin_name):
    try:
        module = __import__(f"plugins.{plugin_name}", fromlist=[""])
        return module
    except ImportError:
        print(f"Failed to import plugin: {plugin_name}")
        return None

def execute_plugin_command(plugin_name, command, *args):
    """Executes a command from a specified plugin.
    by importing the plugin module and calling the command function with provided arguments.
    Args:
        plugin_name (str): The name of the plugin.
        command (str): The command to execute.
        *args: Arguments to pass to the command function."""
    plugin_module = import_plugin(plugin_name)
    if plugin_module and hasattr(plugin_module, command):
        func = getattr(plugin_module, command)
        return func(*args)
    else:
        print(f"Command '{command}' not found in plugin '{plugin_name}'.")
        return None

def list_plugins():
    return plugin_names