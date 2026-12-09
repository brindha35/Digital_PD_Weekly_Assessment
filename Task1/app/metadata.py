
from datetime import datetime, timezone


def add_metadata(chunks, allowed_roles=None):
    """Add required metadata to every chunk."""

    if allowed_roles is None:
        allowed_roles = ["HR", "Manager", "Employee"]

    created_date = datetime.now(timezone.utc).isoformat()

    for chunk in chunks:
        chunk["created_date"] = created_date
        chunk["last_synced_at"] = created_date
        chunk["allowed_roles"] = allowed_roles

    return chunks
