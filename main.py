import streamlit as st

# Title and Logo
st.title("💰 Expense Tracker App")
st.subheader("Welcome Sameer!")

# Initialize data (list ko save rakhne ke liye)
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# Sidebar Menu
menu = ["Add Expense", "View All Expenses", "View Total Kharcha"]
choice = st.sidebar.selectbox("Kahan Jana Hai?", menu)

if choice == "Add Expense":
    st.header("Naya Kharcha Daalo")
    date = st.date_input("Date")
    category = st.selectbox("Category", ["Food", "Travel", "Makeup", "Books", "Other"])
    description = st.text_input("Detail")
    amount = st.number_input("Amount", min_value=0.0, step=1.0)
    
    if st.button("Save Karein"):
        expense = {"date": date, "category": category, "description": description, "amount": amount}
        st.session_state.expenses.append(expense)
        st.success("DONE BRO! Kharcha add ho gaya.")

elif choice == "View All Expenses":
    st.header("Aapka Sara Kharcha")
    if len(st.session_state.expenses) == 0:
        st.warning("Abhi tak koi kharcha nahi kiya. Jao pehle paise udao!")
    else:
        st.table(st.session_state.expenses)

elif choice == "View Total Kharcha":
    total = sum(item['amount'] for item in st.session_state.expenses)
    st.metric("Total Kharcha", f"₹{total}")