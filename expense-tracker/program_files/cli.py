from datetime import date
from pathlib import Path
from .database import TransactionRepository
from .importer import CSVImporter
from .reports import MonthlyReport
from .charts import ChartGenerator


def valid_month(text):
    try:
        year, month = text.split("-")
        if len(year) != 4 or len(month) != 2:
            return False
        date(int(year), int(month), 1)
        return True
    except (ValueError, TypeError):
        return False


def run():
    repo = TransactionRepository()
    importer = CSVImporter()
    reporter = MonthlyReport()
    print("\n=== Expense Tracker CLI ===")

    while True:
        print("\n1. Import transactions from CSV")
        print("2. View monthly summary")
        print("3. Save monthly spending chart")
        print("4. Show transaction count")
        print("5. Exit")

        try:
            choice = input("Choose an option (1-5): ").strip()

            if choice == "5":
                print("Goodbye!")
                break

            if choice == "1":
                path = (
                    input("CSV file path [sample_transactions.csv]: ").strip()
                    or "sample_transactions.csv"
                )
                transactions = importer.load(path.strip('"'))
                added = repo.add_many(transactions)
                print(
                    f"Imported {added} new transactions "
                    f"({len(transactions) - added} duplicates skipped)."
                )

            elif choice in ("2", "3"):
                month = input("Month (YYYY-MM): ").strip()

                if not valid_month(month):
                    print("Please enter a valid month, e.g. 2026-01.")
                    continue

                summary = reporter.summarise(repo.for_month(month))

                if choice == "2":
                    reporter.display(month, summary)
                else:
                    path = ChartGenerator().save(month, summary)
                    print(f"Chart saved to: {path}")

            elif choice == "4":
                print(f"Stored transactions: {repo.count()}")

            else:
                print("Please choose 1, 2, 3, 4 or 5.")

        except (OSError, ValueError, RuntimeError) as exc:
            print(f"Error: {exc}")

        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
