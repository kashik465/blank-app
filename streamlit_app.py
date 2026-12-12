
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Personal Finance Manager",
    page_icon="💰",
    layout="wide"
)

# Application heading
st.title("💰 Personal Finance Manager")

st.write(
    "Manage your income, expenses and savings "
    "in one place."
)

# Sidebar
st.sidebar.title("Navigation")

st.sidebar.write("Welcome to your finance manager!")

# Main section
st.header("Your Financial Dashboard")

st.info(
    "Your financial journey starts here. "
    "Login or register to manage your finances."
)

# Footer
st.divider()

st.caption("Personal Finance Manager | Built with Python")
