
import streamlit as st
import pandas as pd
import os
from datetime import date

FILE = "expenses.csv"
CATEGORIES = ["Food", "Travel", "Study", "Bills", "Fun"]

st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# Premium dark theme
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080f2b, #171044, #090d27);
    color: white;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101b48, #171044);
    border-right: 1px solid #5744a5;
}
h1, h2, h3 {
    color: #ffffff !important;
}
p, label, span {
    color: #eeeeff;
}
div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(90deg, #f7bd35, #ffdc73);
    color: #10102b;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    padding: 10px 22px;
}
div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: #ffffff;
    color: #15153a;
    border: 1px solid #f7bd35;
}
div[data-testid="stMetric"] {
    background: linear-gradient(135deg, #17275a, #29205a);
    border: 1px solid #6652a8;
    padding: 18px;
    border-radius: 15px;
}
div[data-testid="stMetricValue"] {
    color: #ffcf52;
}
input, textarea {
    border-radius: 8px !important;
}
</style>
""", unsafe_allow_html=True)

# Create CSV if missing
if not os.path.exists(FILE):
    pd.DataFrame(
        columns=["date", "category", "description", "amount"]
    ).to_csv(FILE, index=False)

def load_expenses():
    return pd.read_csv(FILE)

def save_expense(expense):
    df = load_expenses()
    df = pd.concat([df, pd.DataFrame([expense])], ignore_index=True)
    df.to_csv(FILE, index=False)

# Sidebar
st.sidebar.markdown("# 💰 Personal")
st.sidebar.markdown("## Expense Tracker")
st.sidebar.caption("TRACK • MANAGE • SAVE")
st.sidebar.markdown("---")

menu = st.sidebar.selectbox(
    "Choose an Option",
    ["Add Expense", "View Expenses", "Filter Expenses", "Expense Summary"]
)

st.sidebar.markdown("---")
st.sidebar.info("✨ Small steps today, big savings tomorrow!")

# Header
st.title("💰 Personal Expense Tracker")
st.write("Manage your daily expenses easily!")
st.markdown("---")

df = load_expenses()

# Dashboard metrics
if not df.empty:
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0)
    total = df["amount"].sum()
    records = len(df)
    biggest = df["amount"].max()
else:
    total = 0
    records = 0
    biggest = 0

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("💰 Total Expenses", f"Rs. {total:,.2f}")

with col2:
    st.metric("📋 Total Records", records)

with col3:
    st.metric("⭐ Biggest Expense", f"Rs. {biggest:,.2f}")

st.markdown("---")

# Add Expense
if menu == "Add Expense":
    st.header("➕ Add New Expense")

    with st.form("expense_form"):
        col1, col2 = st.columns(2)

        with col1:
            expense_date = st.date_input("Date", value=date.today())
            category = st.selectbox("Category", CATEGORIES)

        with col2:
            description = st.text_input("Description")
            amount = st.number_input(
                "Amount (Rs.)",
                min_value=0.01,
                step=10.0
            )

        submit = st.form_submit_button("➕ Add Expense")

        if submit:
            if description.strip():
                expense = {
                    "date": expense_date.strftime("%Y-%m-%d"),
                    "category": category,
                    "description": description.strip(),
                    "amount": amount
                }
                save_expense(expense)
                st.success("Expense added successfully!")
                st.rerun()
            else:
                st.error("Please enter a description.")

# View Expenses
elif menu == "View Expenses":
    st.header("📋 All Expenses")

    if df.empty:
        st.info("No expenses found.")
    else:
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.metric("Total Expenses", f"Rs. {total:,.2f}")

# Filter Expenses
elif menu == "Filter Expenses":
    st.header("🔍 Filter Expenses")

    if df.empty:
        st.info("No expenses found.")
    else:
        filter_type = st.radio(
            "Filter By",
            ["Category", "Month"],
            horizontal=True
        )

        if filter_type == "Category":
            category = st.selectbox("Select Category", CATEGORIES)
            filtered = df[df["category"] == category]
        else:
            df["month"] = df["date"].astype(str).str[:7]
            months = sorted(df["month"].unique(), reverse=True)
            month = st.selectbox("Select Month", months)
            filtered = df[df["month"] == month].drop(columns=["month"])

        st.dataframe(filtered, use_container_width=True, hide_index=True)

        if not filtered.empty:
            st.success(
                f"Filtered Total: Rs. {filtered['amount'].sum():,.2f}"
            )
        else:
            st.warning("No matching expenses found.")

# Expense Summary
elif menu == "Expense Summary":
    st.header("📊 Expense Summary")

    if df.empty:
        st.info("No expenses found.")
    else:
        summary = df.groupby("category")["amount"].sum()

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Category-wise Expenses")
            st.bar_chart(summary)

        with col2:
            st.subheader("💰 Grand Total")
            st.metric("Total Spent", f"Rs. {total:,.2f}")

            biggest_expense = df.loc[df["amount"].idxmax()]

            st.markdown("### ⭐ Biggest Expense")
            st.write("Date:", biggest_expense["date"])
            st.write("Category:", biggest_expense["category"])
            st.write("Description:", biggest_expense["description"])
            st.write("Amount:", f"Rs. {biggest_expense['amount']:,.2f}")
