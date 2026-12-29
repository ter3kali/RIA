# RIA

RIA is a terminal-based personal assistant written in Python and powered by
[Ollama](https://ollama.com/). It provides a password-protected menu for
selecting, installing, and chatting with local language models, plus a simple
plugin system.

RIA continues the EMLII assistant concept with Ollama-based models that can be
managed directly from the terminal.

## Features

- Password-protected terminal interface
- Interactive chat with locally installed Ollama models
- Numbered model selection
- Persistent default-model setting
- Ollama model installation from the terminal
- Password changes at runtime
- Plugin discovery

## Prerequisites

- Python 3.8 or newer
- Ollama installed and running
- The `ollama` and `bcrypt` Python packages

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

On the first launch, RIA prompts you to set a password and then asks you to
restart the program. On later launches, enter a username and that password to
access the main menu.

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

Models are identified by their position in Ollama's model list. For example,
`1` selects the first model displayed by `ollama list`.

During chat, enter:

- `q`, `quit`, or `exit` to return to the main menu
- `cm` or `change model` to choose another model for the session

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
Ollama model indices start at `1`, so set the model through RIA's menu or update
`config.json` to match an installed model.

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

## Plugins

Python files placed in the `plugins/` directory are listed by RIA. The included
`filehasher` plugin exposes a `hash_file(file_path)` command that returns a
SHA-256 digest.

RIA also loads the plugin module at startup, so plugins should avoid running
interactive or sensitive operations when their module is imported.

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

### Reset the login

To configure a new local password, stop RIA and remove `password.txt`. Restart
RIA and set the password again.
