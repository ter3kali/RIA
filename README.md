# RIA

RIA is a terminal-based personal assistant written in Python and powered by
[Ollama](https://ollama.com/). It provides a password-protected terminal menu,
local Ollama model selection and chat, model installation, password changes,
and a small Python plugin loader.

RIA continues the EMLII assistant concept with local Ollama models managed
directly from the terminal.

## Features

- Password-protected terminal login
- Interactive chat with local Ollama models
- Numbered model selection from `ollama.list()`
- Persistent default-model setting in `config.json`
- Ollama model installation from the terminal
- Runtime password changes
- Plugin discovery and command execution through `plugin.py`
- File hashing and hash-algorithm detection through the included `filehasher`
  plugin

## Prerequisites

- Python 3.8 or newer
- Ollama installed and running
- The `ollama` and `bcrypt` Python packages
- A terminal that supports ANSI colors; the current terminal setup uses Windows
  `mode con:` and `cls` behavior

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/ter3kali/RIA.git
   cd RIA
   ```

2. Install the Python dependencies:

   ```bash
   python -m pip install ollama bcrypt
   ```

3. Install Ollama and make sure the Ollama service is running. Then pull at least
   one model, for example:

   ```bash
   ollama pull llama3.2
   ```

## Usage

Start RIA from the repository directory:

```bash
python RIA.py
```

On the first launch, RIA prompts you to set a password, writes its bcrypt hash
to `password.txt`, and exits. Restart RIA and enter any username plus that
password to access the main menu. The username is not stored or checked.

The menu provides these options:

| Option | Action |
| --- | --- |
| `1` | Change the default model |
| `2` | Start a chat |
| `3` | Change the password |
| `4` | List available Ollama models |
| `5` | Install a model |
| `6` | List available plugins |
| `7` | Exit |

Models are identified by their position in the list returned by
`ollama.list()`. For example, `1` selects the first model returned by Ollama.
The `Show available models` option prints `Model_1`, `Model_2`, and so on.

During chat, enter:

- `q`, `quit`, or `exit` to return to the main menu
- `cm` or `change model` to change the persistent default model

## Configuration

RIA stores local settings in the following files:

- `config.json` contains the numeric default model index.
- `password.txt` contains the bcrypt hash of the RIA login password.

The default configuration is:

```json
{
  "default_model": 1
}
```

If `config.json` is missing, RIA creates it with model `3` as the fallback.
The checked-in configuration currently uses model `1`. Ollama model indices
start at `1`, so set the model through RIA's menu or update `config.json` to
match an installed model.

> [!IMPORTANT]
> `password.txt` is local authentication state, not a secure credential store.
> Do not commit real passwords or password hashes, and do not expose RIA on an
> untrusted network. The login compares a bcrypt hash locally and does not
> provide account or access-control security.

## Example

```text
[1]  Change default model
[2]  Start chatting
[3]  Change password
[4]  Show available models
[5]  Install model
[6]  List available plugins
[7]  Exit

You ❯ 2
```

## Project Structure

| File | Purpose |
| --- | --- |
| `RIA.py` | Terminal UI, login, menu, chat, password, and model settings |
| `engine.py` | Ollama package wrapper for listing, generating, and pulling models |
| `plugin.py` | Plugin discovery, import, command execution, and metadata loading |
| `plugins/filehasher.py` | File hashing and hash-algorithm detection |
| `plugins/filehasher.json` | Command descriptions for the filehasher plugin |
| `config.json` | Persistent default model number |
| `password.txt` | Local bcrypt password hash |

RIA reads configuration and password files from the current working directory,
so start it from the repository directory as shown in Usage.

## Plugins

Python files placed in `plugins/` are discovered by `plugin.list_plugins()`.
Plugin files whose names begin with `_` are skipped. The included `filehasher`
plugin provides:

```python
from plugin import execute_plugin_command

digest = execute_plugin_command("filehasher", "hash_file", "example.txt")
algorithm_matches = execute_plugin_command(
    "filehasher", "detect_hash", digest, "example.txt"
)
```

`hash_file(path, algorithm="sha256")` returns a hexadecimal digest.
`detect_hash(hash_value, path=None)` returns candidate algorithms by hash
length. If `path` is supplied, it returns only algorithms that reproduce the
given hash for that file.

Plugin command execution imports the plugin when the command is requested.
Only normal functions defined by that plugin can be executed; private functions
and functions imported from another module are rejected. Plugin metadata is
read from `plugins/<plugin_name>.json` by `plugin.plugin_properties()`.

The RIA menu's plugin option is intended to list plugin names, but its current
call path passes `None` to `show_box()` after `list_available_plugins()` prints
the status message. This can raise a `TypeError`; it does not expose an
interactive plugin-command runner.

## Troubleshooting

### Ollama is unavailable

Confirm that both Ollama and the Python package are installed:

```bash
ollama --version
python -m pip show ollama
ollama list
```

### Invalid model number

Choose a model number from the `Show available models` menu. Model numbers
correspond to the models currently returned by Ollama.

### Ollama Python package errors

`engine.py` handles a missing `ollama` package by returning an availability
message. Confirm the package is installed in the same Python environment used
to start RIA:

```bash
python -m pip show ollama
python -m pip install ollama
```

### Reset the login

To configure a new local password, stop RIA and remove `password.txt`. Restart
RIA and set the password again.
