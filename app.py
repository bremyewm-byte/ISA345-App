import streamlit as st

st.title("Accounting Management Application")

accounts = {
    1: 90,
    2: 210,
    3: 50,
    4: 1050,
    5: 1000
}

account = st.selectbox("Select Account ID", list(accounts))

st.metric("Account Balance", f"${accounts[account]:,.2f}")

st.metric("Total Account Balances", "$2,400.00")
