import importlib
import inspect
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PLUGIN_DIR = os.path.join(BASE_DIR, "plugins")
os.makedirs(PLUGIN_DIR, exist_ok=True)

if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)  # so plugins are imported from next to this script


def list_plugins():
    """Return the names of all plugins in the plugins folder."""
    return sorted(
        f[:-3] for f in os.listdir(PLUGIN_DIR)
        if f.endswith(".py") and not f.startswith("_")
    )


def import_plugin(plugin_name):
    """Import a plugin by name. Returns None if it can't be loaded."""
    if plugin_name not in list_plugins():
        print(f"No plugin named '{plugin_name}' in {PLUGIN_DIR}")
        return None
    try:
        return importlib.import_module(f"plugins.{plugin_name}")
    except Exception as e:  # also catches syntax errors inside the plugin
        print(f"Failed to import plugin '{plugin_name}': {type(e).__name__}: {e}")
        return None


def execute_plugin_command(plugin_name, command, *args):
    """Run a function defined in a plugin and return its result."""
    module = import_plugin(plugin_name)
    if module is None:
        return None

    func = getattr(module, command, None)
    # Only allow public functions written in the plugin itself, not imported ones
    if (command.startswith("_")
            or not inspect.isfunction(func)
            or func.__module__ != module.__name__):
        print(f"Command '{command}' not found in plugin '{plugin_name}'.")
        return None

    return func(*args)


if __name__ == "__main__":
    print("Available plugins:", ", ".join(list_plugins()) or "none")
    test_file = r"C:\Users\USER\Desktop\folders\RIA\CODE_PROJECTS.code-workspace"
    print(execute_plugin_command("filehasher", "hash_file", test_file))