import pandas as pd
from src.db_config import get_connection

def load_csv_to_mysql(csv_path):
    df = pd.read_csv(csv_path)

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO expenses
    (expense_date, category, amount, payment_method, description)
    VALUES (%s, %s, %s, %s, %s)
    """

    for _, row in df.iterrows():
        values = (
            row["expense_date"],
            row["category"],
            float(row["amount"]),
            row["payment_method"],
            row["description"]
        )
        cursor.execute(query, values)

    conn.commit()
    cursor.close()
    conn.close()

    print("CSV data inserted successfully into MySQL.")


if __name__ == "__main__":
    load_csv_to_mysql("data/expenses.csv")