from datetime import datetime

from database import initialize_database
from expenses import VALID_CATEGORIES, add_expense, get_current_date, list_expenses
from reports import monthly_summary


def read_date() -> str:
    value = input(f"Date (YYYY-MM-DD, default {get_current_date()}): ").strip()
    if not value:
        return get_current_date()

    datetime.strptime(value, "%Y-%m-%d")
    return value


def read_amount() -> float:
    value = input("Amount: ").strip()
    amount = float(value)
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    return amount


def choose_category() -> str:
    print("Categories:", ", ".join(VALID_CATEGORIES))
    return input("Category: ").strip().title()


def display_expenses(expenses) -> None:
    if not expenses:
        print("\nNo expenses found.")
        return

    print("\nID | Date       | Amount   | Category       | Description")
    print("-" * 70)
    for expense in expenses:
        print(
            f"{expense['id']:2} | {expense['expense_date']} | "
            f"{expense['amount']:8.2f} | {expense['category']:<14} | "
            f"{expense['description']}"
        )


def add_expense_flow() -> None:
    try:
        expense_date = read_date()
        amount = read_amount()
        category = choose_category()
        description = input("Description: ").strip()
        add_expense(expense_date, amount, category, description)
        print("Expense added successfully.")
    except (ValueError, TypeError) as error:
        print(f"Invalid expense: {error}")


def view_expenses_flow() -> None:
    display_expenses(list_expenses())


def search_expenses_flow() -> None:
    category = input("Category filter (leave blank for all): ").strip().title()
    month = input("Month filter YYYY-MM (leave blank for all): ").strip()
    display_expenses(list_expenses(category=category or None, month=month or None))


def monthly_summary_flow() -> None:
    month = input("Month (YYYY-MM): ").strip()
    try:
        datetime.strptime(month, "%Y-%m")
        total, categories = monthly_summary(month)
        print(f"\nMonthly summary for {month}")
        print(f"Total: {total:.2f}")
        if categories:
            for category, amount in categories:
                print(f"- {category}: {amount:.2f}")
        else:
            print("No expenses found for this month.")
    except ValueError:
        print("Month must use YYYY-MM format.")


def main() -> None:
    initialize_database()

    actions = {
        "1": add_expense_flow,
        "2": view_expenses_flow,
        "3": search_expenses_flow,
        "4": monthly_summary_flow,
    }

    while True:
        print(
            "\nPersonal Expense Tracker\n"
            "1. Add expense\n"
            "2. View expenses\n"
            "3. Search expenses\n"
            "4. Monthly summary\n"
            "5. Exit"
        )
        choice = input("Choose an option: ").strip()

        if choice == "5":
            print("Goodbye.")
            break

        action = actions.get(choice)
        if action:
            action()
        else:
            print("Please choose an option from 1 to 5.")


if __name__ == "__main__":
    main()
