# CASESTUDYCOMPTHINK
Final Project Group 05

Rayyan Pradipa Hazali/2606897904
Hadiyanto Effendi/2606819726
Rifat Luthfirrahman/2606819884


Personal Expense Tracker: A Python application to record income and expenses, set category budget limits, view transaction history, and check financial summaries or budget warnings by month (YYYY-MM) or all time via a CLI menu or Tkinter GUI.

Python Version & How to Run
Python Version: Python 3.10+
-Run Program:
  ```bash
  python main.py


> Required Elements Location

-Data Models & Formatting (models.py):

Category class — category representation and formatting/normalization.
Transaction class — transaction record (type, category, amount, note, date) and format_row().
Wallet class — holds owner, initial_balance, transactions, category limits, add_transaction(), and set_category_limit().
format_currency() function — formats numeric amounts into currency display strings.

Core Business Logic & Summaries (logic.py):
calculate_summary() function — computes total income, expenses, and balance/net for a month (YYYY-MM) or all time.
group_expenses_by_category() function — groups expense amounts per category for a given period.
check_budget_warnings() function — compares spent amounts against category limits and returns budget status/warnings.

-CLI Menu & Mode Entry Point (main.py):

read_positive_float() & read_non_empty_text() functions — input validation and retry loops.
print_summary() & print_transactions() functions — formatted terminal output for summaries, category breakdowns, warnings, and transactions.
run_cli() & main() functions — runs interactive CLI menu or launches GUI/CLI mode.

-Tkinter GUI (gui.py):
ExpenseTrackerGUI class — tabbed Tkinter interface (Transactions, Category Budget, Summary & Warnings) with input validation and pop-up alerts.
run_gui() function — starts the Tkinter main loop.
Unit Tests (test_logic.py):
unittest.TestCase test classes/methods — verifies summary calculations, category grouping, budget warnings, and edge cases.


LINKS:
REPO: https://github.com/jelimangga/CASESTUDYCOMPTHINK.git
DEMO: https://youtu.be/GnWeUjizlV0?si=hUZ9Zhi523XD-TeW

Tools:
Gemini for help designing the Gui and for Debugging lines of codes
VSCODE for writing code
Github Colaboratory Platform
OBS for recording
Discord for recording together
