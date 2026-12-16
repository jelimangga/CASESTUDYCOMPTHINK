import tkinter as tk
from tkinter import messagebox, ttk

from logic import calculate_summary, check_budget_warnings, group_expenses_by_category
from models import Wallet, format_currency


class ExpenseTrackerGUI:
    """Tkinter GUI interface for Personal Expense Tracker."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Personal Expense Tracker")
        self.root.geometry("740x520")

        self.wallet = Wallet(owner="User", initial_balance=0.0)
        self._build_ui()

    def _build_ui(self) -> None:
        top_frame = ttk.Frame(self.root, padding=10)
        top_frame.pack(fill="x")

        ttk.Label(top_frame, text="Wallet Owner:").pack(side="left")
        self.owner_var = tk.StringVar(value=self.wallet.owner)
        ttk.Entry(top_frame, textvariable=self.owner_var, width=25).pack(side="left", padx=6)
        ttk.Button(top_frame, text="Set Owner", command=self._update_owner).pack(side="left")

        notebook = ttk.Notebook(self.root, padding=10)
        notebook.pack(fill="both", expand=True)

        self.tx_tab = ttk.Frame(notebook, padding=10)
        self.budget_tab = ttk.Frame(notebook, padding=10)
        self.summary_tab = ttk.Frame(notebook, padding=10)

        notebook.add(self.tx_tab, text="Transactions")
        notebook.add(self.budget_tab, text="Category Budget")
        notebook.add(self.summary_tab, text="Summary & Warnings")

        self._build_tx_tab()
        self._build_budget_tab()
        self._build_summary_tab()

    def _update_owner(self) -> None:
        name = self.owner_var.get().strip()
        if not name:
            messagebox.showerror("Invalid Input", "Owner name cannot be empty.")
            return
        self.wallet.owner = name
        self._refresh_summary()
        messagebox.showinfo("Updated", f"Wallet owner updated to '{name}'.")

    def _build_tx_tab(self) -> None:
        form = ttk.Frame(self.tx_tab)
        form.pack(fill="x")

        ttk.Label(form, text="Type:").grid(row=0, column=0, sticky="w", pady=4)
        self.tx_type_var = tk.StringVar(value="expense")
        ttk.Combobox(
            form,
            textvariable=self.tx_type_var,
            values=["income", "expense"],
            state="readonly",
            width=18,
        ).grid(row=0, column=1, sticky="w", padx=6, pady=4)

        ttk.Label(form, text="Category:").grid(row=1, column=0, sticky="w", pady=4)
        self.cat_var = tk.StringVar()
        ttk.Entry(form, textvariable=self.cat_var, width=21).grid(row=1, column=1, sticky="w", padx=6, pady=4)

        ttk.Label(form, text="Amount:").grid(row=2, column=0, sticky="w", pady=4)
        self.amount_var = tk.StringVar()
        ttk.Entry(form, textvariable=self.amount_var, width=21).grid(row=2, column=1, sticky="w", padx=6, pady=4)

        ttk.Label(form, text="Note (optional):").grid(row=3, column=0, sticky="w", pady=4)
        self.note_var = tk.StringVar()
        ttk.Entry(form, textvariable=self.note_var, width=32).grid(row=3, column=1, sticky="w", padx=6, pady=4)

        ttk.Label(form, text="Date YYYY-MM-DD:").grid(row=4, column=0, sticky="w", pady=4)
        self.date_var = tk.StringVar()
        ttk.Entry(form, textvariable=self.date_var, width=21).grid(row=4, column=1, sticky="w", padx=6, pady=4)

        ttk.Button(form, text="Add Transaction", command=self._add_transaction).grid(
            row=5, column=1, sticky="w", padx=6, pady=8
        )

        self.tx_output = tk.Text(self.tx_tab, height=11)
        self.tx_output.pack(fill="both", expand=True, pady=(8, 0))
        self._refresh_transactions()

    def _add_transaction(self) -> None:
        category = self.cat_var.get().strip()
        if not category:
            messagebox.showerror("Invalid Input", "Category cannot be empty.")
            return

        try:
            amount = float(self.amount_var.get().strip())
        except ValueError:
            messagebox.showerror("Invalid Input", "Amount must be a number.")
            return

        if amount <= 0:
            messagebox.showerror("Invalid Input", "Amount must be greater than 0.")
            return

        tx_type = self.tx_type_var.get().strip()
        note = self.note_var.get().strip()
        date = self.date_var.get().strip()

        tx = self.wallet.add_transaction(tx_type, category, amount, note, date)
        self.cat_var.set("")
        self.amount_var.set("")
        self.note_var.set("")
        self.date_var.set("")

        self._refresh_transactions()
        self._refresh_summary()
        messagebox.showinfo("Saved", f"Transaction saved:\n{tx.format_row()}")

    def _refresh_transactions(self) -> None:
        self.tx_output.delete("1.0", tk.END)
        if not self.wallet.transactions:
            self.tx_output.insert(tk.END, "No transactions recorded yet.\n")
            return
        for tx in self.wallet.transactions:
            self.tx_output.insert(tk.END, tx.format_row() + "\n")

    def _build_budget_tab(self) -> None:
        ttk.Label(self.budget_tab, text="Category:").grid(row=0, column=0, sticky="w", pady=4)
        self.budget_cat_var = tk.StringVar()
        ttk.Entry(self.budget_tab, textvariable=self.budget_cat_var, width=24).grid(
            row=0, column=1, sticky="w", padx=6, pady=4
        )

        ttk.Label(self.budget_tab, text="Monthly Limit:").grid(row=1, column=0, sticky="w", pady=4)
        self.budget_limit_var = tk.StringVar()
        ttk.Entry(self.budget_tab, textvariable=self.budget_limit_var, width=24).grid(
            row=1, column=1, sticky="w", padx=6, pady=4
        )

        ttk.Button(self.budget_tab, text="Save Budget", command=self._set_budget).grid(
            row=2, column=1, sticky="w", padx=6, pady=8
        )

    def _set_budget(self) -> None:
        category = self.budget_cat_var.get().strip()
        if not category:
            messagebox.showerror("Invalid Input", "Category cannot be empty.")
            return

        try:
            limit = float(self.budget_limit_var.get().strip())
        except ValueError:
            messagebox.showerror("Invalid Input", "Budget limit must be a number.")
            return

        if limit <= 0:
            messagebox.showerror("Invalid Input", "Budget limit must be greater than 0.")
            return

        self.wallet.set_category_limit(category, limit)
        self.budget_cat_var.set("")
        self.budget_limit_var.set("")

        self._refresh_summary()
        messagebox.showinfo("Saved", f"Budget for '{category.title()}' set to {format_currency(limit)}.")

    def _build_summary_tab(self) -> None:
        top = ttk.Frame(self.summary_tab)
        top.pack(fill="x")

        ttk.Label(top, text="Month (YYYY-MM, blank = All Time):").pack(side="left")
        self.month_var = tk.StringVar()
        ttk.Entry(top, textvariable=self.month_var, width=14).pack(side="left", padx=6)
        ttk.Button(top, text="Refresh Summary", command=self._refresh_summary).pack(side="left")

        self.summary_output = tk.Text(self.summary_tab, height=18)
        self.summary_output.pack(fill="both", expand=True, pady=(8, 0))
        self._refresh_summary()

    def _refresh_summary(self) -> None:
        month = self.month_var.get().strip()
        label = month if month else "All Time"
        income, expense, balance = calculate_summary(self.wallet, month)
        by_cat = group_expenses_by_category(self.wallet.transactions, month)
        warnings = check_budget_warnings(self.wallet, month)

        lines = [
            f"=== FINANCIAL SUMMARY ({label}) ===",
            f"Owner          : {self.wallet.owner}",
            f"Total Income   : {format_currency(income)}",
            f"Total Expenses : {format_currency(expense)}",
            f"{'Current Balance' if not month else 'Monthly Net'}    : {format_currency(balance)}",
            "",
            "--- Expenses by Category ---",
        ]

        if not by_cat:
            lines.append("No expense records found.")
        else:
            for category, amount in by_cat.items():
                lines.append(f"{category:<16} : {format_currency(amount)}")

        lines.append("")
        lines.append("--- Budget Status ---")
        for category, spent, limit, status in warnings:
            lines.append(
                f"{category:<16} | Spent: {format_currency(spent)} | "
                f"Limit: {format_currency(limit)} | {status}"
            )

        self.summary_output.delete("1.0", tk.END)
        self.summary_output.insert(tk.END, "\n".join(lines))


def run_gui() -> None:
    """Start the Tkinter GUI window."""
    root = tk.Tk()
    ExpenseTrackerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    run_gui()