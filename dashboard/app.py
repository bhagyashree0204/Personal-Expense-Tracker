import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from src.analysis import fetch_expenses

st.set_page_config(
    page_title="Expense Intelligence Dashboard",
    page_icon="💸",
    layout="wide"
)

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

/* REMOVE STREAMLIT HEADER */
header {
    visibility: hidden;
}

[data-testid="stToolbar"] {
    visibility: hidden;
}

[data-testid="stDecoration"] {
    visibility: hidden;
}

[data-testid="stStatusWidget"] {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* REMOVE TOP SPACE */
.block-container {
    padding-top: 1rem;
}

/* MAIN APP */
.stApp {
    background: linear-gradient(135deg, #020617, #0f172a, #1e293b);
    color: white;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #020617, #0f172a, #1e293b);
    border-right: 1px solid rgba(56, 189, 248, 0.25);
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #38bdf8;
    font-weight: 800;
}

[data-testid="stSidebar"] label {
    color: #e2e8f0;
    font-weight: 600;
}

[data-testid="stSidebar"] .stMultiSelect {
    background: rgba(255,255,255,0.05);
    border-radius: 12px;
}

[data-testid="stSidebar"] [data-baseweb="select"] {
    background-color: rgba(15, 23, 42, 0.95);
    border-radius: 12px;
}

[data-testid="stSidebar"] [data-baseweb="tag"] {
    background-color: #38bdf8;
    color: #020617;
    font-weight: 700;
    border-radius: 10px;
}

/* TITLE */
.main-title {
    text-align: center;
    font-size: 50px;
    font-weight: 900;
    color: #38bdf8;
    margin-bottom: 5px;
}

.sub-title {
    text-align: center;
    color: #cbd5e1;
    font-size: 18px;
    margin-bottom: 30px;
}

/* KPI CARDS */
.card {
    background: rgba(255,255,255,0.08);
    padding: 24px;
    border-radius: 20px;
    border: 1px solid rgba(255,255,255,0.15);
    box-shadow: 0 10px 30px rgba(0,0,0,0.35);
    text-align: center;
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-6px);
    border: 1px solid rgba(56,189,248,0.45);
}

.card h2 {
    color: #22c55e;
    font-size: 32px;
}

.card p {
    color: #e2e8f0;
    font-size: 15px;
}

/* DATAFRAME */
[data-testid="stDataFrame"] {
    border-radius: 15px;
    overflow: hidden;
}

/* BUTTON */
.stDownloadButton button {
    background: linear-gradient(135deg, #38bdf8, #22c55e);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 18px;
    font-weight: 700;
}

.stDownloadButton button:hover {
    background: linear-gradient(135deg, #0ea5e9, #16a34a);
    color: white;
}

</style>
""", unsafe_allow_html=True)

# =========================
# TITLE
# =========================

st.markdown(
    "<div class='main-title'>💸 Expense Intelligence Dashboard</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='sub-title'>Smart Personal Finance Analytics using Python + MySQL + Streamlit</div>",
    unsafe_allow_html=True
)

# =========================
# LOAD DATA
# =========================

df = fetch_expenses()

df["expense_date"] = df["expense_date"].astype(str)

# =========================
# SIDEBAR
# =========================

st.sidebar.markdown(
    """
    <div style="
        padding:18px;
        border-radius:18px;
        background: linear-gradient(135deg, rgba(56,189,248,0.18), rgba(34,197,94,0.12));
        border:1px solid rgba(56,189,248,0.35);
        text-align:center;
        margin-bottom:20px;
    ">
        <h2 style="color:#38bdf8;">🔍 Smart Filters</h2>
        <p style="color:#cbd5e1; font-size:14px;">
            Analyze your financial data dynamically
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

selected_categories = st.sidebar.multiselect(
    "Select Categories",
    df["category"].unique(),
    default=df["category"].unique()
)

selected_methods = st.sidebar.multiselect(
    "Select Payment Methods",
    df["payment_method"].unique(),
    default=df["payment_method"].unique()
)

budget_limit = st.sidebar.slider(
    "Set Monthly Budget",
    min_value=1000,
    max_value=50000,
    value=10000,
    step=500
)

# =========================
# FILTER DATA
# =========================

filtered_df = df[
    (df["category"].isin(selected_categories)) &
    (df["payment_method"].isin(selected_methods))
]

# =========================
# KPIs
# =========================

total_spend = filtered_df["amount"].sum()
avg_spend = filtered_df["amount"].mean()
max_spend = filtered_df["amount"].max()
transactions = len(filtered_df)

top_category = (
    filtered_df.groupby("category")["amount"]
    .sum()
    .sort_values(ascending=False)
    .index[0]
)

# =========================
# KPI CARDS
# =========================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(
        f"""
        <div class='card'>
            <p>Total Spending</p>
            <h2>₹{total_spend:,.0f}</h2>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f"""
        <div class='card'>
            <p>Average Expense</p>
            <h2>₹{avg_spend:,.0f}</h2>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        f"""
        <div class='card'>
            <p>Highest Expense</p>
            <h2>₹{max_spend:,.0f}</h2>
        </div>
        """,
        unsafe_allow_html=True
    )

with col4:
    st.markdown(
        f"""
        <div class='card'>
            <p>Total Transactions</p>
            <h2>{transactions}</h2>
        </div>
        """,
        unsafe_allow_html=True
    )

st.write("")

# =========================
# DATA PREP
# =========================

category_df = (
    filtered_df.groupby("category")["amount"]
    .sum()
    .reset_index()
    .sort_values(by="amount", ascending=False)
)

payment_df = (
    filtered_df.groupby("payment_method")["amount"]
    .sum()
    .reset_index()
)

daily_df = (
    filtered_df.groupby("expense_date")["amount"]
    .sum()
    .reset_index()
)

monthly_df = (
    filtered_df.groupby("month")["amount"]
    .sum()
    .reset_index()
)

# =========================
# CHARTS ROW 1
# =========================

col5, col6 = st.columns(2)

with col5:
    st.subheader("🏆 Category-wise Spending")

    fig = px.bar(
        category_df,
        x="category",
        y="amount",
        text="amount",
        color="amount",
        color_continuous_scale="Turbo",
        title="Top Spending Categories"
    )

    fig.update_traces(
        texttemplate="₹%{text:.0f}",
        textposition="outside"
    )

    fig.update_layout(
        template="plotly_dark",
        height=420
    )

    st.plotly_chart(fig, use_container_width=True)

with col6:
    st.subheader("🍩 Payment Method Analysis")

    fig = px.pie(
        payment_df,
        names="payment_method",
        values="amount",
        hole=0.55,
        title="Payment Distribution"
    )

    fig.update_layout(
        template="plotly_dark",
        height=420
    )

    st.plotly_chart(fig, use_container_width=True)

# =========================
# CHARTS ROW 2
# =========================

col7, col8 = st.columns(2)

with col7:
    st.subheader("📈 Daily Spending Trend")

    fig = px.area(
        daily_df,
        x="expense_date",
        y="amount",
        markers=True,
        title="Daily Expense Flow"
    )

    fig.update_layout(
        template="plotly_dark",
        height=420
    )

    st.plotly_chart(fig, use_container_width=True)

with col8:
    st.subheader("📊 Monthly Spending Trend")

    fig = px.line(
        monthly_df,
        x="month",
        y="amount",
        markers=True,
        title="Monthly Expense Growth"
    )

    fig.update_traces(
        line=dict(width=5)
    )

    fig.update_layout(
        template="plotly_dark",
        height=420
    )

    st.plotly_chart(fig, use_container_width=True)

# =========================
# BUDGET GAUGE
# =========================

st.subheader("🔥 Financial Health Gauge")

fig = go.Figure(go.Indicator(
    mode="gauge+number+delta",
    value=total_spend,
    delta={"reference": budget_limit},
    title={"text": "Budget Usage"},
    gauge={
        "axis": {"range": [0, budget_limit * 1.5]},
        "bar": {"color": "#38bdf8"},
        "steps": [
            {"range": [0, budget_limit * 0.5], "color": "#14532d"},
            {"range": [budget_limit * 0.5, budget_limit], "color": "#854d0e"},
            {"range": [budget_limit, budget_limit * 1.5], "color": "#7f1d1d"},
        ],
        "threshold": {
            "line": {"color": "red", "width": 4},
            "thickness": 0.75,
            "value": budget_limit
        }
    }
))

fig.update_layout(
    template="plotly_dark",
    height=420
)

st.plotly_chart(fig, use_container_width=True)

# =========================
# INSIGHTS
# =========================

st.subheader("💡 Smart Spending Insights")

col9, col10, col11 = st.columns(3)

with col9:
    st.info(f"Your highest spending category is **{top_category}**.")

with col10:
    if total_spend > budget_limit:
        st.error("You have crossed your selected budget limit.")
    else:
        st.success("You are within your selected budget limit.")

with col11:
    st.warning(f"You made **{transactions}** expense transactions.")

# =========================
# DATASET
# =========================

st.subheader("📋 Expense Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# =========================
# DOWNLOAD BUTTON
# =========================

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Expense Report",
    data=csv,
    file_name="expense_report.csv",
    mime="text/csv"
)