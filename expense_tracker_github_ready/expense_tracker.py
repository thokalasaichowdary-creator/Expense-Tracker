import csv
import os
from collections import defaultdict
from datetime import datetime

DATA_FILE = "expenses.csv"
SAMPLE_FILE = "messy_expenses_sample.csv"
FIELDS = ["date", "category", "amount", "note"]


def load_expenses():
    """Load valid saved expenses from expenses.csv."""
    expenses = []
    if not os.path.exists(DATA_FILE):
        return expenses

    with open(DATA_FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                date = datetime.strptime(row["date"].strip(), "%Y-%m-%d")
                amount = float(row["amount"])
                if amount <= 0 or not row["category"].strip():
                    continue
                expenses.append({
                    "date": date.strftime("%Y-%m-%d"),
                    "category": row["category"].strip(),
                    "amount": amount,
                    "note": (row.get("note") or "").strip()
                })
            except (ValueError, KeyError, TypeError):
                continue
    return expenses


def add_expense():
    print("\n--- Add Expense ---")
    date_text = input("Date (YYYY-MM-DD): ").strip()
    category = input("Category (Food/Travel/Study/etc.): ").strip()
    amount_text = input("Amount: ").strip()
    note = input("Note: ").strip()

    try:
        date = datetime.strptime(date_text, "%Y-%m-%d")
        amount = float(amount_text)
        if amount <= 0:
            raise ValueError
        if not category:
            print("Category cannot be empty.")
            return
    except ValueError:
        print("Invalid date or amount. Please try again.")
        return

    file_exists = os.path.exists(DATA_FILE)
    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if not file_exists or os.path.getsize(DATA_FILE) == 0:
            writer.writeheader()
        writer.writerow({
            "date": date.strftime("%Y-%m-%d"),
            "category": category,
            "amount": f"{amount:.2f}",
            "note": note
        })
    print("Expense saved successfully!")


def show_totals():
    expenses = load_expenses()
    if not expenses:
        print("\nNo valid expenses found yet.")
        return

    category_totals = defaultdict(float)
    month_totals = defaultdict(float)

    for item in expenses:
        category_totals[item["category"]] += item["amount"]
        month_totals[item["date"][:7]] += item["amount"]

    print("\n--- Total by Category ---")
    for category, total in sorted(category_totals.items()):
        print(f"{category}: {total:.2f}")

    print("\n--- Total by Month ---")
    for month, total in sorted(month_totals.items()):
        print(f"{month}: {total:.2f}")

    print(f"\nGrand Total: {sum(x['amount'] for x in expenses):.2f}")


def import_messy_csv():
    print("\n--- Import Messy CSV ---")
    path = input(f"CSV file path (press Enter for {SAMPLE_FILE}): ").strip()
    if not path:
        path = SAMPLE_FILE

    if not os.path.exists(path):
        print(f"File not found: {path}")
        print("Place the CSV file in this project folder and try again.")
        return

    imported = 0
    skipped = 0
    reasons = defaultdict(int)

    with open(path, "r", newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        if not reader.fieldnames or not set(FIELDS).issubset(
            {name.strip().lower() for name in reader.fieldnames if name}
        ):
            print("Import failed: CSV must contain date, category, amount, note columns.")
            return

        with open(DATA_FILE, "a", newline="", encoding="utf-8") as target:
            writer = csv.DictWriter(target, fieldnames=FIELDS)
            if not os.path.exists(DATA_FILE) or os.path.getsize(DATA_FILE) == 0:
                writer.writeheader()

            for line_number, row in enumerate(reader, start=2):
                normalized = {
                    (key.strip().lower() if key else ""): value
                    for key, value in row.items()
                }
                try:
                    date_text = (normalized.get("date") or "").strip()
                    category = (normalized.get("category") or "").strip()
                    amount_text = (normalized.get("amount") or "").strip()
                    note = (normalized.get("note") or "").strip()

                    datetime.strptime(date_text, "%Y-%m-%d")
                    amount = float(amount_text)
                    if amount <= 0:
                        raise ValueError("amount must be greater than zero")
                    if not category:
                        raise ValueError("category is empty")

                    writer.writerow({
                        "date": date_text,
                        "category": category,
                        "amount": f"{amount:.2f}",
                        "note": note
                    })
                    imported += 1
                except ValueError as error:
                    skipped += 1
                    reason = str(error)
                    if "does not match format" in reason:
                        reason = "invalid date (use YYYY-MM-DD)"
                    elif "could not convert" in reason:
                        reason = "amount is not a number"
                    reasons[reason] += 1
                    print(f"Skipped row {line_number}: {reason}")
                except Exception:
                    skipped += 1
                    reasons["missing or malformed data"] += 1
                    print(f"Skipped row {line_number}: missing or malformed data")

    print(f"\nImport complete. Imported: {imported}, Skipped: {skipped}")
    if reasons:
        print("Skip reasons:")
        for reason, count in sorted(reasons.items()):
            print(f"- {reason}: {count}")


def main():
    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Add expense")
        print("2. View totals by category and month")
        print("3. Import messy sample CSV")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_totals()
        elif choice == "3":
            import_messy_csv()
        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
