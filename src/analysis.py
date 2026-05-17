import pandas as pd
from src.db_config import get_connection


def fetch_expenses():
    conn = get_connection()

    query = "SELECT * FROM expenses"

    df = pd.read_sql(query, conn)

    conn.close()

    df["expense_date"] = pd.to_datetime(df["expense_date"])

    df["month"] = df["expense_date"].dt.strftime("%Y-%m")

    return df


def total_spending(df):
    return df["amount"].sum()


def category_spending(df):
    return (
        df.groupby("category")["amount"]
        .sum()
        .reset_index()
    )


def monthly_spending(df):
    return (
        df.groupby("month")["amount"]
        .sum()
        .reset_index()
    )


def payment_method_spending(df):
    return (
        df.groupby("payment_method")["amount"]
        .sum()
        .reset_index()
    )


def highest_category(df):

    result = (
        df.groupby("category")["amount"]
        .sum()
        .sort_values(ascending=False)
    )

    return result.index[0], result.iloc[0]