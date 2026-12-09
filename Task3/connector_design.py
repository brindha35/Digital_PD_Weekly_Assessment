
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
REGISTRY_PATH = BASE_DIR / "output" / "sync_registry.json"


SYNC_INTERVAL_HOURS = 6


def load_registry():
    if REGISTRY_PATH.exists():
        with open(REGISTRY_PATH, "r", encoding="utf-8") as file:
            return json.load(file)

    return {}


def save_registry(registry):
    REGISTRY_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(REGISTRY_PATH, "w", encoding="utf-8") as file:
        json.dump(registry, file, indent=4)


def sync_google_drive_document(file_id, filename):

    registry = load_registry()

    now = datetime.now(timezone.utc)

    previous = registry.get(file_id)

    if previous:
        last_synced = datetime.fromisoformat(
            previous["last_synced_at"]
        )

        next_sync = last_synced + timedelta(
            hours=SYNC_INTERVAL_HOURS
        )

        if now < next_sync:
            print(f"SKIPPED: {filename} is already fresh.")
            return

    # Sandbox connector design:
    # A real Google Drive API integration would download
    # the latest file version here.

    registry[file_id] = {
        "filename": filename,
        "connector": "Google Drive",
        "last_synced_at": now.isoformat(),
        "sync_interval_hours": SYNC_INTERVAL_HOURS,
        "status": "SYNCED"
    }

    save_registry(registry)

    print(f"SYNCED: {filename}")
    print(f"last_synced_at: {now.isoformat()}")


if __name__ == "__main__":

    sync_google_drive_document(
        "drive_file_001",
        "company_policy.txt"
    )

    sync_google_drive_document(
        "drive_file_002",
        "employee_policy.txt"
    )

    print("\nCurrent Sync Registry:")
    print(json.dumps(load_registry(), indent=4))
