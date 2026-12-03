from database import get_connection


def monthly_summary(month: str) -> tuple[float, list[tuple[str, float]]]:
    with get_connection() as connection:
        total_row = connection.execute(
            """
            SELECT COALESCE(SUM(amount), 0)
            FROM expenses
            WHERE substr(expense_date, 1, 7) = ?
            """,
            (month,),
        ).fetchone()

        category_rows = connection.execute(
            """
            SELECT category, SUM(amount) AS total
            FROM expenses
            WHERE substr(expense_date, 1, 7) = ?
            GROUP BY category
            ORDER BY total DESC, category ASC
            """,
            (month,),
        ).fetchall()

    return float(total_row[0]), [
        (row["category"], float(row["total"])) for row in category_rows
    ]
