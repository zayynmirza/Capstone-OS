import csv


def export_rows(path, rows):
    """Write a list of dictionaries to a CSV file."""
    if not rows:
        raise ValueError("Cannot export an empty result set.")

    fieldnames = list(rows[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    return path
