import json
import sqlite3
import sys
from pathlib import Path
from watchlist.cli import run
from watchlist.database import WatchlistTracker

HERE = Path(__file__).parent
SETTINGS = HERE / "settings.json"


def load_settings():
    """Return the settings as a dictionary, or stop with a message saying what to do."""
    try:
        with open(SETTINGS, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"No {SETTINGS.name}. Copy settings.example.json to settings.json.")
        sys.exit(1)


def main():
    settings = load_settings()
    tracker = WatchlistTracker(sqlite3.connect(HERE / settings["database"]))
    try:
        run(tracker)
    finally:
        tracker.close()


if __name__ == "__main__":
    main()
