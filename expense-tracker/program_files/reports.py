from collections import defaultdict
from decimal import Decimal


class MonthlyReport:
    def summarise(self, transactions):
        spending = defaultdict(lambda: Decimal("0"))
        income = Decimal("0")

        for transaction in transactions:
            if transaction.amount < 0:
                spending[transaction.category] += -transaction.amount
            else:
                income += transaction.amount

        expenses = sum(spending.values(), Decimal("0"))

        return {
            "income": income,
            "expenses": expenses,
            "balance": income - expenses,
            "categories": dict(sorted(spending.items())),
        }

    def display(self, month, summary):
        print(f"\nMonthly summary: {month}")
        print(f"Income:   £{summary['income']:.2f}")
        print(f"Expenses: £{summary['expenses']:.2f}")
        print(f"Net:      £{summary['balance']:.2f}")
        print("Spending by category:")

        if not summary["categories"]:
            print("  No expenses this month.")

        for category, amount in summary["categories"].items():
            print(f"  {category:<18} £{amount:.2f}")
