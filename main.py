from gui import run_gui
from logic import calculate_summary, check_budget_warnings, group_expenses_by_category
from models import Wallet, format_currency


def read_positive_float(prompt: str) -> float:
    """Read a positive decimal number from input and retry on invalid values."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Input must be a number. Please try again.")
            continue

        if value <= 0:
            print("Value must be greater than 0. Please try again.")
            continue

        return value


def read_non_empty_text(prompt: str) -> str:
    """Read a non-empty string from input and retry if blank."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Input cannot be empty. Please try again.")


def print_summary(wallet: Wallet, month: str = "") -> None:
    """Display summary, category breakdown, and budget warnings for a month or all time."""
    label = month.strip() if month.strip() else "All Time"
    income, expense, balance = calculate_summary(wallet, month)

    print(f"\n=== FINANCIAL SUMMARY ({label}) ===")
    print(f"Owner           : {wallet.owner}")
    if not month.strip():
        print(f"Initial Balance : {format_currency(wallet.initial_balance)}")
    print(f"Total Income    : {format_currency(income)}")
    print(f"Total Expenses  : {format_currency(expense)}")
    print(
        f"{'Current Balance' if not month.strip() else 'Monthly Net'}     : {format_currency(balance)}"
    )

    by_cat = group_expenses_by_category(wallet.transactions, month)
    print("\n--- Expenses by Category ---")
    if not by_cat:
        print("No expense records found.")
    else:
        for category, amount in by_cat.items():
            print(f"{category:<16} : {format_currency(amount):>14}")

    warnings = check_budget_warnings(wallet, month)
    print("\n--- Budget Status ---")
    for category, spent, limit, status in warnings:
        print(
            f"{category:<16} | Spent: {format_currency(spent):>14} | "
            f"Limit: {format_currency(limit):>14} | {status}"
        )


def print_transactions(wallet: Wallet) -> None:
    """Display all recorded transactions."""
    print("\n=== TRANSACTION HISTORY ===")
    if not wallet.transactions:
        print("No transactions recorded yet.")
        return

    for tx in wallet.transactions:
        print(tx.format_row())


def run_cli() -> None:
    """Run the CLI menu for Personal Expense Tracker."""
    print("=== PERSONAL EXPENSE TRACKER ===")
    owner_name = read_non_empty_text("Enter wallet owner name: ")
    wallet = Wallet(owner=owner_name, initial_balance=0.0)

    while True:
        print("\nMenu:")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. Set Category Budget")
        print("4. View All Transactions")
        print("5. View Monthly Summary & Budget Warnings")
        print("0. Exit")

        choice = input("Choose an option (0-5): ").strip()

        match choice:
            case "1":
                category = read_non_empty_text("Income category (e.g., Salary, Bonus): ")
                amount = read_positive_float("Income amount: ")
                note = input("Note (optional): ").strip()
                date = input("Date YYYY-MM-DD (leave blank for today): ").strip()
                tx = wallet.add_transaction("income", category, amount, note, date)
                print(f"Income saved: {tx.format_row()}")

            case "2":
                category = read_non_empty_text("Expense category (e.g., Food, Transport): ")
                amount = read_positive_float("Expense amount: ")
                note = input("Note (optional): ").strip()
                date = input("Date YYYY-MM-DD (leave blank for today): ").strip()
                tx = wallet.add_transaction("expense", category, amount, note, date)
                print(f"Expense saved: {tx.format_row()}")

            case "3":
                category = read_non_empty_text("Budget category name: ")
                limit = read_positive_float("Monthly budget limit: ")
                wallet.set_category_limit(category, limit)
                print(f"Budget for '{category.title()}' set to {format_currency(limit)}.")

            case "4":
                print_transactions(wallet)

            case "5":
                month = input("Enter month YYYY-MM (leave blank for all time): ").strip()
                print_summary(wallet, month)

            case "0":
                print("Thank you for using Personal Expense Tracker.")
                break

            case _:
                print("Invalid menu choice. Please enter a number from 0 to 5.")


def main() -> None:
    """Choose between GUI (Tkinter) and CLI menu."""
    print("=== PERSONAL EXPENSE TRACKER ===")
    print("1. Launch GUI (Tkinter)")
    print("2. Launch CLI Menu")
    mode = input("Select mode (1-2, default 1): ").strip()

    if mode == "2":
        run_cli()
    else:
        run_gui()


if __name__ == "__main__":
    main()