import json
from pathlib import Path

DATA_FILE = Path("data/notes.json")


def load_notes():
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_notes(notes):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(notes, file, indent=2, ensure_ascii=False)
