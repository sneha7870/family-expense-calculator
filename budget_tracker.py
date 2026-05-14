import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime, date

# ======================================================
# PAGE SETTINGS
# ======================================================

st.set_page_config(
    page_title="Expense Calculator",
    page_icon="💰",
    layout="centered"
)

# ======================================================
# CUSTOM CSS
# ======================================================

st.markdown("""
<style>

.stApp {
    background-color: #0f172a;
    color: white;
}

h1,h2,h3,h4 {
    color: white;
}

.main-title {
    text-align: center;
    background: linear-gradient(135deg,#2563eb,#7c3aed);
    padding: 25px;
    border-radius: 20px;
    margin-bottom: 20px;
    color: white;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.3);
}

.main-title h1 {
    font-size: 42px;
    margin-bottom: 5px;
}

.main-title p {
    font-size: 16px;
    color: #e2e8f0;
}

.card {
    background: #1e293b;
    padding: 20px;
    border-radius: 18px;
    margin-bottom: 18px;
    border: 1px solid #334155;
}

.total-card {
    background: linear-gradient(135deg,#16a34a,#15803d);
    padding: 22px;
    border-radius: 18px;
    text-align: center;
    margin-top: 15px;
    margin-bottom: 15px;
    color: white;
}

.total-amount {
    font-size: 42px;
    font-weight: bold;
}

.expense-box {
    background: #111827;
    padding: 15px;
    border-radius: 14px;
    margin-bottom: 10px;
    border-left: 5px solid #3b82f6;
}

.expense-price {
    font-size: 22px;
    font-weight: bold;
    color: #22c55e;
}

.stButton>button {
    background: linear-gradient(135deg,#2563eb,#7c3aed);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px;
    width: 100%;
    font-weight: bold;
    font-size: 16px;
}

.stButton>button:hover {
    background: linear-gradient(135deg,#1d4ed8,#6d28d9);
}

</style>
""", unsafe_allow_html=True)

# ======================================================
# USER LOGIN
# ======================================================

st.sidebar.title("👤 User Login")

username = st.sidebar.text_input(
    "Enter Your Name"
)

if username.strip() == "":
    st.warning("Please enter your name in sidebar")
    st.stop()

# ======================================================
# AUTO USER FILE
# ======================================================

safe_username = username.strip().replace(" ", "_").lower()

DATA_FILE = f"{safe_username}_expenses.json"

# ======================================================
# LOAD DATA
# ======================================================

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

# ======================================================
# SAVE DATA
# ======================================================

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

expenses = load_data()

# ======================================================
# HEADER
# ======================================================

st.markdown("""
<div class="main-title">
    <h1>💰 Expense Calculator</h1>
    <p>Simple Daily Expense Tracker</p>
</div>
""", unsafe_allow_html=True)

# ======================================================
# USER DISPLAY
# ======================================================

st.markdown(f"""
<div style="
background:#1e293b;
padding:12px;
border-radius:12px;
margin-bottom:20px;
text-align:center;
color:white;
font-weight:bold;
">
Logged in as: {username}
</div>
""", unsafe_allow_html=True)

# ======================================================
# ADD EXPENSE
# ======================================================

st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("➕ Add Expense")

with st.form("expense_form", clear_on_submit=True):

    item = st.text_input(
        "Item Name",
        placeholder="Example: Milk, Vegetables, Recharge"
    )

    amount = st.number_input(
        "Price (₹)",
        min_value=0.0,
        step=10.0
    )

    expense_date = st.date_input(
        "Date",
        value=date.today()
    )

    submit = st.form_submit_button("Add Expense")

    if submit:

        if item.strip() != "" and amount > 0:

            expenses.append({
                "item": item,
                "amount": amount,
                "date": str(expense_date)
            })

            save_data(expenses)

            st.success(f"✅ Added: {item} - ₹{amount:.0f}")

            st.rerun()

        else:
            st.error("Please enter item name and amount")

st.markdown('</div>', unsafe_allow_html=True)

# ======================================================
# TODAY'S EXPENSES
# ======================================================

today = str(date.today())

today_expenses = [
    e for e in expenses
    if e["date"] == today
]

today_total = sum(e["amount"] for e in today_expenses)

st.subheader("📅 Today's Expenses")

if today_expenses:

    for e in reversed(today_expenses):

        col1, col2 = st.columns([4,1])

        with col1:
            st.markdown(f"""
            <div class="expense-box">
                <div style="font-size:18px;font-weight:bold;color:white;">
                    {e['item']}
                </div>
                <div style="font-size:13px;color:#94a3b8;">
                    {e['date']}
                </div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="expense-box" style="text-align:center;">
                <div class="expense-price">
                    ₹{e['amount']:.0f}
                </div>
            </div>
            """, unsafe_allow_html=True)

else:
    st.info("No expenses added today")

# ======================================================
# TODAY TOTAL
# ======================================================

st.markdown(f"""
<div class="total-card">
    <div style="font-size:14px;">TODAY'S TOTAL EXPENSE</div>
    <div class="total-amount">₹{today_total:.0f}</div>
</div>
""", unsafe_allow_html=True)

# ======================================================
# MONTHLY TOTAL
# ======================================================

current_month = datetime.now().month
current_year = datetime.now().year

monthly_total = 0

for e in expenses:

    d = datetime.strptime(e["date"], "%Y-%m-%d")

    if d.month == current_month and d.year == current_year:
        monthly_total += e["amount"]

st.markdown(f"""
<div class="total-card">
    <div style="font-size:14px;">
        MONTHLY EXPENSE ({datetime.now().strftime("%B %Y")})
    </div>
    <div class="total-amount">₹{monthly_total:.0f}</div>
</div>
""", unsafe_allow_html=True)

# ======================================================
# ALL EXPENSES WITH EDIT OPTION
# ======================================================

st.subheader("🧾 All Expenses")

if expenses:

    expenses = sorted(expenses, key=lambda x: x["date"], reverse=True)

    for i, e in enumerate(expenses):

        with st.container():

            col1, col2, col3 = st.columns([4,2,2])

            with col1:
                st.markdown(f"""
                <div class="expense-box">
                    <div style="font-size:18px;font-weight:bold;color:white;">
                        {e['item']}
                    </div>
                    <div style="font-size:13px;color:#94a3b8;">
                        {e['date']}
                    </div>
                </div>
                """, unsafe_allow_html=True)

            with col2:
                st.markdown(f"""
                <div class="expense-box" style="text-align:center;">
                    <div class="expense-price">
                        ₹{e['amount']:.0f}
                    </div>
                </div>
                """, unsafe_allow_html=True)

            with col3:

                if st.button(f"✏️ Edit", key=f"edit_{i}"):

                    st.session_state[f"editing_{i}"] = True

            # ==================================================
            # EDIT FORM
            # ==================================================

            if st.session_state.get(f"editing_{i}", False):

                st.markdown("### Edit Expense")

                new_item = st.text_input(
                    "Item Name",
                    value=e["item"],
                    key=f"item_{i}"
                )

                new_amount = st.number_input(
                    "Amount",
                    value=float(e["amount"]),
                    key=f"amount_{i}"
                )

                col_save, col_delete = st.columns(2)

                # SAVE
                with col_save:

                    if st.button("💾 Save Changes", key=f"save_{i}"):

                        expenses[i]["item"] = new_item
                        expenses[i]["amount"] = new_amount

                        save_data(expenses)

                        st.success("Expense Updated Successfully")

                        st.session_state[f"editing_{i}"] = False

                        st.rerun()

                # DELETE
                with col_delete:

                    if st.button("🗑️ Delete", key=f"delete_{i}"):

                        expenses.pop(i)

                        save_data(expenses)

                        st.success("Expense Deleted")

                        st.rerun()

else:
    st.info("No expenses added yet")

# ======================================================
# EXPENSE TABLE
# ======================================================

st.subheader("📊 Expense Table")

if expenses:

    df = pd.DataFrame(expenses)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

# ======================================================
# DELETE ALL
# ======================================================

st.markdown("---")

with st.expander("🗑️ Delete All Expenses"):

    st.warning("This will permanently delete all expenses.")

    if st.button("Delete Everything"):

        expenses = []

        save_data(expenses)

        st.success("All expenses deleted")

        st.rerun()
