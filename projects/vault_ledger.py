import json
import os
from datetime import datetime


class Transaction:
    """Base class representing a financial transaction."""

    def __init__(self, amount: float, category: str, note: str = "", date: str = None):
        if amount <= 0:
            raise ValueError("Transaction amount must be greater than zero.")
        self.amount = round(float(amount), 2)
        self.category = category.strip().title()
        self.note = note.strip()
        self.date = date or datetime.now().strftime("%Y-%m-%d %H:%M")

    def to_dict(self) -> dict:
        return {
            "type": self.__class__.__name__,
            "amount": self.amount,
            "category": self.category,
            "note": self.note,
            "date": self.date,
        }


class Income(Transaction):
    """Represents money added to the account."""

    def signed_amount(self) -> float:
        return self.amount


class Expense(Transaction):
    """Represents money spent from the account."""

    def signed_amount(self) -> float:
        return -self.amount


class LedgerManager:
    """Manages transactions, balance rules, category analytics, and JSON storage."""

    def __init__(self, owner: str, min_balance: float = 1000.0, storage_file: str = "ledger_data.json"):
        self.owner = owner
        self.min_balance = min_balance
        self.storage_file = storage_file
        self.transactions: list[Transaction] = []
        self._load()

    def get_balance(self) -> float:
        return round(sum(t.signed_amount() for t in self.transactions), 2)

    def add_income(self, amount: float, category: str, note: str = "") -> None:
        tx = Income(amount, category, note)
        self.transactions.append(tx)
        self._save()
        print(f"[+] Recorded Income: ₹{tx.amount:,.2f} ({tx.category})")

    def add_expense(self, amount: float, category: str, note: str = "") -> None:
        tx = Expense(amount, category, note)
        projected_balance = self.get_balance() - tx.amount
        if projected_balance < self.min_balance:
            raise ValueError(
                f"Transaction blocked: Balance cannot drop below minimum threshold of ₹{self.min_balance:,.2f}."
            )
        self.transactions.append(tx)
        self._save()
        print(f"[-] Recorded Expense: ₹{tx.amount:,.2f} ({tx.category})")

    def category_summary(self) -> dict[str, float]:
        totals: dict[str, float] = {}
        for tx in self.transactions:
            if isinstance(tx, Expense):
                totals[tx.category] = round(totals.get(tx.category, 0.0) + tx.amount, 2)
        return dict(sorted(totals.items(), key=lambda item: item[1], reverse=True))

    def generate_report(self) -> None:
        total_income = sum(t.amount for t in self.transactions if isinstance(t, Income))
        total_expense = sum(t.amount for t in self.transactions if isinstance(t, Expense))
        savings_rate = ((total_income - total_expense) / total_income * 100) if total_income > 0 else 0.0

        print("\n" + "=" * 48)
        print(f"FINANCIAL SUMMARY — {self.owner.upper()}")
        print("=" * 48)
        print(f"Current Balance : ₹{self.get_balance():,.2f}")
        print(f"Total Income    : ₹{total_income:,.2f}")
        print(f"Total Expenses  : ₹{total_expense:,.2f}")
        print(f"Savings Rate    : {savings_rate:.1f}%")
        print("-" * 48)
        print("Expenses by Category:")
        summary = self.category_summary()
        if not summary:
            print("  No expenses recorded yet.")
        else:
            for cat, amt in summary.items():
                print(f"  • {cat:<18}: ₹{amt:,.2f}")
        print("=" * 48 + "\n")

    def _save(self) -> None:
        data = {
            "owner": self.owner,
            "min_balance": self.min_balance,
            "transactions": [t.to_dict() for t in self.transactions],
        }
        with open(self.storage_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def _load(self) -> None:
        if not os.path.exists(self.storage_file):
            return
        with open(self.storage_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        for item in data.get("transactions", []):
            cls = Income if item["type"] == "Income" else Expense
            self.transactions.append(
                cls(item["amount"], item["category"], item.get("note", ""), item.get("date"))
            )


def main():
    ledger = LedgerManager(owner="Maulik Prajapati", min_balance=1000.0)
    while True:
        print("1. Add Income  2. Add Expense  3. View Report  4. Exit")
        choice = input("Select an option: ").strip()
        try:
            if choice == "1":
                amt = float(input("Amount (₹): "))
                cat = input("Source (e.g., Freelance, Salary): ")
                note = input("Note (optional): ")
                ledger.add_income(amt, cat, note)
            elif choice == "2":
                amt = float(input("Amount (₹): "))
                cat = input("Category (e.g., Food, Travel, Books): ")
                note = input("Note (optional): ")
                ledger.add_expense(amt, cat, note)
            elif choice == "3":
                ledger.generate_report()
            elif choice == "4":
                break
            else:
                print("Invalid option.")
        except ValueError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()