import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
EXPENSES_FILE = BASE_DIR / "expenses.json"

BASE_DIR = Path(__file__).resolve().parent
EXPENSES_FILE = BASE_DIR/"expenses.json"


def load_expenses():
    if EXPENSES_FILE.exists():
        with open(EXPENSES_FILE, "r") as file:
            return json.load(file)
    return []


def save_expenses(expenses):
    with open(EXPENSES_FILE, "w") as file:
        json.dump(expenses, file, indent=4 )