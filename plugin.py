import os

os.makedirs("plugins", exist_ok=True)

plugins = [f for f in os.listdir("plugins") if f.endswith(".py")] # List all Python files in the plugins directory

plugin_names = ', '.join([os.path.splitext(f)[0] for f in plugins]) # Extract the plugin names without the .py extension

#print(f"Available Plugins: {', '.join(plugin_names)}")

def import_plugin(plugin_name):
    """Imports a plugin module by name.
    Args:
        plugin_name (str): The name of the plugin to import."""
    
    try:
        module = __import__(f"plugins.{plugin_name}", fromlist=[""]) # Import the plugin module from the plugins directory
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
    if plugin_module and hasattr(plugin_module, command): # Check if the command exists in the plugin module
        func = getattr(plugin_module, command) # Get the command function from the plugin module
        return func(*args) # Call the command function with provided arguments and return the result
    else:
        print(f"Command '{command}' not found in plugin '{plugin_name}'.")
        return None

def list_plugins():
    return plugin_names
list_plugins()
execute_plugin_command("filehasher", "hash_file", "C:\\Users\\USER\\Desktop\\folders\\RIA\\CODE_PROJECTS.code-workspace") # Debugging line to test the filehasher plugin with an example file
