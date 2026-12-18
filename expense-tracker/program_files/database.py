import sqlite3
from decimal import Decimal
from pathlib import Path
from .models import Transaction
from datetime import date


class TransactionRepository:
    def __init__(self, path="expenses.db"):
        self.path = str(path)
        with self._connect() as connection:
            connection.execute(
                """CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT NOT NULL,
                    description TEXT NOT NULL,
                    amount TEXT NOT NULL,
                    category TEXT NOT NULL,
                    UNIQUE(date, description, amount)
                )"""
            )

    def _connect(self):
        return sqlite3.connect(self.path)

    def add_many(self, transactions):
        with self._connect() as connection:
            before = connection.total_changes
            connection.executemany(
                """INSERT OR IGNORE INTO transactions
                    (date, description, amount, category)
                    VALUES (?, ?, ?, ?)""",
                [
                    (
                        t.date.isoformat(),
                        t.description,
                        str(t.amount),
                        t.category,
                    )
                    for t in transactions
                ],
            )
            return connection.total_changes - before

    def for_month(self, month):
        with self._connect() as connection:
            rows = connection.execute(
                """SELECT date, description, amount, category
                    FROM transactions
                    WHERE substr(date, 1, 7) = ?
                    ORDER BY date, id""",
                (month,),
            ).fetchall()

        return [
            Transaction(date.fromisoformat(d), desc, Decimal(amt), cat)
            for d, desc, amt, cat in rows
        ]

    def count(self):
        with self._connect() as connection:
            return connection.execute(
                "SELECT COUNT(*) FROM transactions"
            ).fetchone()[0]
