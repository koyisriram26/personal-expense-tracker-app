from datetime import date, datetime
import sqlite3
from typing import Optional

from database import get_connection


VALID_CATEGORIES = (
    "Food",
    "Transport",
    "Shopping",
    "Bills",
    "Health",
    "Entertainment",
    "Other",
)


def validate_expense(
    expense_date: str, amount: float, category: str, description: str
) -> None:
    try:
        datetime.strptime(expense_date, "%Y-%m-%d")
    except ValueError as error:
        raise ValueError("Date must use YYYY-MM-DD format.") from error

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    if category not in VALID_CATEGORIES:
        raise ValueError(f"Category must be one of: {', '.join(VALID_CATEGORIES)}")

    if not description.strip():
        raise ValueError("Description cannot be empty.")


def add_expense(
    expense_date: str, amount: float, category: str, description: str
) -> None:
    validate_expense(expense_date, amount, category, description)

    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO expenses (expense_date, amount, category, description)
            VALUES (?, ?, ?, ?)
            """,
            (expense_date, amount, category, description.strip()),
        )
        connection.commit()


def list_expenses(
    category: Optional[str] = None, month: Optional[str] = None
) -> list[sqlite3.Row]:
    query = """
        SELECT id, expense_date, amount, category, description
        FROM expenses
        WHERE 1 = 1
    """
    parameters: list[str] = []

    if category:
        query += " AND category = ?"
        parameters.append(category)

    if month:
        query += " AND substr(expense_date, 1, 7) = ?"
        parameters.append(month)

    query += " ORDER BY expense_date DESC, id DESC"

    with get_connection() as connection:
        return connection.execute(query, parameters).fetchall()


def get_current_date() -> str:
    return date.today().isoformat()
