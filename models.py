from datetime import datetime

# Tuple prevents accidental changes to allowed transaction types
VALID_TYPES = ("income", "expense")


def format_currency(amount: float) -> str:
    """Format a numeric amount into a readable Rupiah string."""
    return f"Rp{amount:,.2f}"


def filter_by_month(transactions: list["Transaction"], month: str = "") -> list["Transaction"]:
    """Filter transactions by 'YYYY-MM', or return all transactions if month is empty."""
    clean_month = month.strip()
    if not clean_month:
        return list(transactions)
    return [tx for tx in transactions if tx.date.startswith(clean_month)]


class Category:
    """Stores a category name and its monthly budget limit."""

    def __init__(self, name: str, monthly_limit: float = 0.0) -> None:
        """Initialize a category with a clean name and budget limit."""
        self.name = name.strip().title()
        self.monthly_limit = float(monthly_limit)

    def change_limit(self, new_limit: float) -> None:
        """Update the monthly budget limit for this category."""
        self.monthly_limit = float(new_limit)

    def show_info(self) -> str:
        """Return a short summary of the category and its limit."""
        return f"{self.name} (limit: {format_currency(self.monthly_limit)})"


class Transaction:
    """Stores one recorded income or expense item."""

    def __init__(
        self,
        tx_id: int,
        tx_type: str,
        category: str,
        amount: float,
        note: str = "",
        date: str = "",
    ) -> None:
        """Initialize a transaction record, defaulting to today's date when blank."""
        clean_type = tx_type.strip().lower()
        if clean_type not in VALID_TYPES:
            raise ValueError(f"Invalid transaction type: {tx_type}")

        self.tx_id = tx_id
        self.tx_type = clean_type
        self.category = category.strip().title()
        self.amount = float(amount)
        self.note = note.strip()
        self.date = datetime.now().strftime("%Y-%m-%d") if date == "" else date.strip()

    def is_expense(self) -> bool:
        """Return True if this transaction represents money spent."""
        return self.tx_type == "expense"

    def format_row(self) -> str:
        """Return a readable single-line summary of the transaction."""
        note_part = f" | {self.note}" if self.note else ""
        return (
            f"#{self.tx_id} | {self.date} | {self.tx_type:<7} | "
            f"{self.category:<14} | {format_currency(self.amount)}{note_part}"
        )


class Wallet:
    """Manages categories, transactions, and ID assignment for the wallet."""

    def __init__(self, owner: str, initial_balance: float = 0.0) -> None:
        """Initialize a wallet with starter categories and an empty transaction list."""
        self.owner = owner.strip()
        self.initial_balance = float(initial_balance)
        self.categories: dict[str, Category] = {
            "Food": Category("Food", 1_000_000),
            "Transport": Category("Transport", 500_000),
            "Allowance": Category("Allowance", 0),
        }
        self.transactions: list[Transaction] = []
        self.next_id: int = 1

    def set_category_limit(self, category_name: str, monthly_limit: float) -> Category:
        """Create a category if missing and update its monthly budget limit."""
        clean_name = category_name.strip().title()
        limit_val = float(monthly_limit)

        if clean_name in self.categories:
            self.categories[clean_name].change_limit(limit_val)
        else:
            self.categories[clean_name] = Category(clean_name, limit_val)
        return self.categories[clean_name]

    def add_transaction(
        self,
        tx_type: str,
        category: str,
        amount: float,
        note: str = "",
        date: str = "",
    ) -> Transaction:
        """Create a Transaction, store it in the wallet, and increment next_id."""
        clean_cat = category.strip().title()
        if clean_cat not in self.categories:
            self.set_category_limit(clean_cat, 0.0)

        tx = Transaction(
            tx_id=self.next_id,
            tx_type=tx_type,
            category=clean_cat,
            amount=amount,
            note=note,
            date=date,
        )
        self.transactions.append(tx)
        self.next_id += 1
        return tx