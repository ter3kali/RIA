"""A small plugin loader.

Put .py files in the "plugins" folder next to this script, then run any
function from them by giving the plugin name and the function name.
"""

# importlib lets us import a module using its name as a string
import importlib
# inspect lets us check what kind of object something is
import inspect
import sys, os, json

# Get the full path of the folder that contains this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Build the path to the "plugins" folder inside that folder
PLUGIN_DIR = os.path.join(BASE_DIR, "plugins")
# Create the plugins folder, without an error if it already exists
os.makedirs(PLUGIN_DIR, exist_ok=True)

# Check whether Python already searches this script's folder for imports
if BASE_DIR not in sys.path:
    # If not, add it to the front of the search list
    sys.path.insert(0, BASE_DIR)


# Define a function that finds the available plugins
def list_plugins():
    """Return the names of all plugins in the plugins folder.

    Returns:
        list[str]: Plugin names in alphabetical order, without ".py".
    """
    # Sort the names collected below and send them back
    return sorted(
        # Cut the last 3 characters (".py") off each file name
        f[:-3] for f in os.listdir(PLUGIN_DIR)
        # Keep only Python files, skipping ones like __init__.py
        if f.endswith(".py") and not f.startswith("_")
    # End of the sorted() call
    )

def plugin_properties(plugin_name):
    try:
        with open('plugins/'+plugin_name+'.json', 'r') as plread:
            plugin_data = json.load(plread)
        return plugin_data["Commands"]
    except FileNotFoundError:
        return {"Commands": {}}

# Define a function that loads one plugin
def import_plugin(plugin_name):
    """Import a plugin by name.

    Args:
        plugin_name (str): The plugin's file name without ".py".

    Returns:
        module or None: The loaded plugin, or None if it can't be loaded.
    """
    # Check that the requested plugin is actually in the folder
    if plugin_name not in list_plugins():
        # Tell the user it wasn't found and where we looked
        print(f"No plugin named '{plugin_name}' in {PLUGIN_DIR}")
        # Stop here with no module
        return None
    # Try the import, since the plugin's code could be broken
    try:
        # Import plugins.<name> and return the module
        return importlib.import_module(f"plugins.{plugin_name}")
    # Catch any error raised while importing, including syntax errors
    except Exception as e:
        # Show the error type and message to help with debugging
        print(f"Failed to import plugin '{plugin_name}': {type(e).__name__}: {e}")
        # Stop here with no module
        return None


# Define a function that runs a command from a plugin
def execute_plugin_command(plugin_name, command, *args):
    """Run a function defined in a plugin and return its result.

    Args:
        plugin_name (str): The plugin's file name without ".py".
        command (str): The name of the function to run.
        *args: Values passed on to that function.

    Returns:
        Whatever the plugin function returns, or None if the plugin
        can't be loaded or the command isn't allowed.
    """
    # Load the requested plugin
    module = import_plugin(plugin_name)
    # Check whether loading failed
    if module is None:
        # Nothing to run, so stop
        return None

    # Look up the command in the plugin, using None if it doesn't exist
    func = getattr(module, command, None)
    # Reject the command if its name starts with "_" (meant to be private)
    if (command.startswith("_")
            # ...or it is missing or not a normal Python function
            or not inspect.isfunction(func)
            # ...or it was imported into the plugin from somewhere else
            or func.__module__ != module.__name__):
        # Tell the user the command isn't available
        print(f"Command '{command}' not found in plugin '{plugin_name}'.")
        # Stop without running anything
        return None

    # Run the function with the given arguments and return its result
    return func(*args)


# Run the code below only when this file is executed directly
if __name__ == "__main__":
    # Show the plugin names, or "none" if the folder is empty
    print("Available plugins:", ", ".join(list_plugins()) or "none")
    # The file to test with (r"" keeps the backslashes as they are)
    test_file = r"C:\Users\USER\Desktop\folders\RIA\CODE_PROJECTS.code-workspace"
    hash_ = "b4e1058b70d5a4ec114aaf9004d88712eb04c73404ad5febc10cefc936c4f800"
    # Run filehasher's hash_file on that file and print the result
    print(execute_plugin_command("filehasher", "detect_hash", hash_))
    print(plugin_properties("filehasher"))