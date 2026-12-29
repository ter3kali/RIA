import importlib

try:
    ollama = importlib.import_module("ollama")
except ImportError:
    ollama = None

"""List Preinstalled Models"""
def show_models():
    if ollama is None:
        return "Ollama is unavailable. Install the 'ollama' Python package to use models."
    models = ollama.list()
    models_no = 0
    for m in models.models:
        models_no += 1
        print(f"Model_{models_no}: {m.model}")

"""Model Usage"""
def use_model(chat, model_number):
    if ollama is None:
        return "Ollama is unavailable. Install the 'ollama' Python package to use models."
    
    if model_number <= 0:
        return 'Invalid model number. Please enter a positive integer.'
    
    try:
        selected_model = ollama.list().models[int(model_number) - 1].model
    except IndexError:
        raise IndexError("Invalid model number. Please try again.")
    except ValueError:
        raise ValueError("Invalid input. Please enter a valid model number.")
    
    r = ollama.generate(model=selected_model, prompt=chat)
    return f"{r.response}"

def install_model(model_name):
    if ollama is None:
        return "Ollama is unavailable. Install the 'ollama' Python package to use models."
    
    try:
        ollama.pull(model_name)
        return f"Model '{model_name}' installed successfully."
    except Exception as e:
        return f"Failed to install model '{model_name}': {str(e)}"

#show_models()
#print(use_model('Hello, how are you?', 3))