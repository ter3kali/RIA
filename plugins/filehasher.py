import hashlib

COMMAND = "hash"

def hash_file(file_path):
    """Hashes the contents of a file using SHA-256."""
    try:
        with open(file_path, "rb") as f:
            file_contents = f.read()
            file_hash = hashlib.sha256(file_contents).hexdigest()
            return file_hash
    except FileNotFoundError:
        return "File not found."
    except Exception as e:
        return f"An error occurred: {e}"