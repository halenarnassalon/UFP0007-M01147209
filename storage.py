import csv
from datetime import date
from pathlib import Path

from equipment import Laptop
from inventory import add_item


DATA_FILE = Path(__file__).with_name("equipment.csv")
HEADER = ["kind", "id", "name", "borrower", "due"]


def save_items(items, path=DATA_FILE):
    temp_file = path.with_suffix(".tmp")

    with temp_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(HEADER)

        for item in items.values():
            if isinstance(item, Laptop):
                kind = "laptop"
            else:
                kind = "camera"

            writer.writerow([
                kind,
                item.get_item_id(),
                item.get_name(),
                item.get_borrower(),
                item.get_due()
            ])

    # Replace the old CSV once all items have been saved.
    temp_file.replace(path)


def load_items(path=DATA_FILE):
    items = {}

    if not path.exists():
        return items

    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file, strict=True)

        if reader.fieldnames != HEADER:
            raise ValueError("Unexpected CSV header.")

        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"Wrong number of columns on line {reader.line_num}.")

            item = add_item(items, row["kind"], row["id"], row["name"])

            if row["borrower"] or row["due"]:
                due_date = date.fromisoformat(row["due"])
                item.restore_loan(row["borrower"], due_date)

    return items