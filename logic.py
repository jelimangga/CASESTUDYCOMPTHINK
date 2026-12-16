from models import Transaction, Wallet, filter_by_month


def calculate_summary(wallet: Wallet, month: str = "") -> tuple[float, float, float]:
    """Calculate total income, total expenses, and balance (optionally for 'YYYY-MM')."""
    filtered_tx = filter_by_month(wallet.transactions, month)
    total_income = 0.0
    total_expense = 0.0

    for tx in filtered_tx:
        if tx.is_expense():
            total_expense += tx.amount
        else:
            total_income += tx.amount

    # Use initial_balance only for all-time summary; monthly summary shows net monthly flow
    base_balance = wallet.initial_balance if not month.strip() else 0.0
    current_balance = base_balance + total_income - total_expense
    return total_income, total_expense, current_balance


def group_expenses_by_category(
    transactions: list[Transaction], month: str = ""
) -> dict[str, float]:
    """Group total expenses by category name (optionally filtered by 'YYYY-MM')."""
    filtered_tx = filter_by_month(transactions, month)
    totals: dict[str, float] = {}

    for tx in filtered_tx:
        if tx.is_expense():
            totals[tx.category] = totals.get(tx.category, 0.0) + tx.amount

    return totals


def check_budget_warnings(
    wallet: Wallet, month: str = ""
) -> list[tuple[str, float, float, str]]:
    """Check spending per category against monthly_limit for a given month (or all time)."""
    expense_by_cat = group_expenses_by_category(wallet.transactions, month)
    warnings: list[tuple[str, float, float, str]] = []

    for cat_name, category_obj in wallet.categories.items():
        limit = category_obj.monthly_limit
        spent = expense_by_cat.get(cat_name, 0.0)

        if limit <= 0:
            status = "NO BUDGET"
        elif spent > limit:
            status = "OVER BUDGET"
        elif spent >= 0.8 * limit:
            status = "NEAR LIMIT (>=80%)"
        else:
            status = "SAFE"

        warnings.append((cat_name, spent, limit, status))

    return warnings