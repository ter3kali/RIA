"""File hashing plugin: hash a file and detect which algorithm made a hash."""

import hashlib
import string

# Algorithms grouped by the number of hex characters they produce
HASH_LENGTHS = {
    32: ["md5"],
    40: ["sha1"],
    56: ["sha224", "sha3_224"],
    64: ["sha256", "sha3_256", "blake2s"],
    96: ["sha384", "sha3_384"],
    128: ["sha512", "sha3_512", "blake2b"],
}


def hash_file(path, algorithm="sha256"):
    """Return a file's hash as a hex string."""
    hasher = hashlib.new(algorithm)
    with open(path, "rb") as f:
        # Read in 64 KB pieces so large files don't fill up memory
        while chunk := f.read(65536):
            hasher.update(chunk)
    return hasher.hexdigest()


def detect_hash(hash_value, path=None):
    """Work out which algorithm produced a hash.

    Args:
        hash_value (str): The hash as a hex string.
        path (str, optional): The file the hash is supposed to belong to.

    Returns:
        list[str]: Without a path, every algorithm with a matching length.
        With a path, only those that reproduce the hash from that file.
    """
    hash_value = hash_value.strip().lower()

    # Reject anything that isn't hexadecimal
    if not all(c in string.hexdigits for c in hash_value):
        return []

    candidates = HASH_LENGTHS.get(len(hash_value), [])
    if path is None:
        return candidates

    # Hash the file with each candidate and keep the ones that match
    return [name for name in candidates if hash_file(path, name) == hash_value]
