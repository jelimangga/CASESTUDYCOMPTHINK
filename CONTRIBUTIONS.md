Contributions

This file summarizes the classes, functions, and features contributed by each team member, aligned with our Git commit history.

 Member A — Rayyan
Classes & Functions:
  `main.py`: `read_positive_float()`, `read_non_empty_text()`, `print_summary()`, `print_transactions()`, `run_cli()`, `main()`
   `gui.py`: `ExpenseTrackerGUI`, `run_gui()`
features:
 Interactive CLI menu and English prompts/labels for adding income and expenses, setting category budgets, viewing transaction history, and checking summaries/warnings.
 Input validation retry loops for numeric and non-empty text inputs.
 Tkinter GUI interface (`Transactions`, `Category Budget`, and `Summary & Warnings` tabs) with input checks and pop-up dialogs.

 Member B — Effan
Classes & Functions:
   `logic.py`: `calculate_summary()`, `group_expenses_by_category()`, `check_budget_warnings()`
  `test_logic.py`: Unit test cases covering summary calculations, category grouping, budget warning thresholds, and edge cases
Features:
  Financial summary calculation (total income, total expenses, balance/monthly net) filtered by `YYYY-MM` or across all time.
  Expense grouping by category and budget limit status/warning evaluation.
  Automated unit testing with Python's `unittest` framework.

Member C — Rifat
Classes & Functions:
   `models.py`: `Category`, `Transaction`, `Wallet`, `format_currency()`
Features:
  * Core data model design for categories, transactions, and wallet state/limits.
  * Transaction creation/recording, category budget assignment, and currency/row formatting helpers.
  * Repository setup, module integration, documentation (`README.md`, `CONTRIBUTIONS.md`), and release/ZIP packaging.