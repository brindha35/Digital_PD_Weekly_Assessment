
import hashlib
from pathlib import Path


def calculate_file_hash(file_path):
    """Calculate SHA-256 hash of a file."""

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for block in iter(lambda: file.read(4096), b""):
            sha256.update(block)

    return sha256.hexdigest()


def has_file_changed(file_path, registry):
    """Check whether a file is new or modified."""

    file_name = Path(file_path).name
    current_hash = calculate_file_hash(file_path)

    previous_hash = registry.get(file_name)

    if previous_hash == current_hash:
        return False, current_hash

    return True, current_hash
