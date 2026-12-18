import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
from .models import Transaction
from .categorizer import Categorizer


class CSVImporter:
    REQUIRED = {"date", "description", "amount"}

    def __init__(self, categorizer=None):
        self.categorizer = categorizer or Categorizer()

    def load(self, path: str) -> list[Transaction]:
        transactions = []
        with Path(path).open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)

            if (
                not reader.fieldnames
                or not self.REQUIRED.issubset(set(reader.fieldnames))
            ):
                raise ValueError("CSV must contain date,description,amount columns")

            for line, row in enumerate(reader, start=2):
                try:
                    day = date.fromisoformat(row["date"].strip())
                    description = row["description"].strip()
                    amount = Decimal(row["amount"].strip())

                    if not description or not amount.is_finite():
                        raise ValueError("Invalid description or amount")

                except (
                    ValueError,
                    InvalidOperation,
                    AttributeError,
                    TypeError,
                ) as exc:
                    raise ValueError(f"Invalid CSV row {line}: {exc}") from exc

                transactions.append(
                    Transaction(
                        day,
                        description,
                        amount,
                        self.categorizer.categorise(description, amount),
                    )
                )

        return transactions
