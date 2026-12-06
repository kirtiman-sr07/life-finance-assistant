from datetime import datetime


def create_entry(category: str, note: str) -> dict:
    timestamp = datetime.now().isoformat(timespec="seconds")
    return {
        "timestamp": timestamp,
        "category": category.strip().lower(),
        "note": note.strip(),
    }


if __name__ == "__main__":
    sample = create_entry("expense", "Bought lunch near campus for Rs 120")
    print(sample)