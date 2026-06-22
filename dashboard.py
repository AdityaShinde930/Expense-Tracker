import streamlit as st
import pandas as pd #Used for handling tables and data.
from datetime import datetime
from database import *
from ai import process_input

create_table()
st.title("AI Expense Tracker")

# ADD
st.header("Add Expense") 
text = st.text_input("Enter expense")   

if st.button("Add"): #Creates a button named Add in Streamlit.
    data = process_input(text)

    if data["amount"] is None:
        st.error("Invalid expense")
    else:
        date = data["date"]

        if not date:
            date = datetime.now().strftime("%Y-%m-%d") #considers current date

        add_expense(date, data["amount"], data["category"], data["description"])
        st.success("Expense Added")
        st.rerun()  #Restarts the Streamlit app execution.

# DISPLAY
expenses = get_expenses()
if expenses:
    df = pd.DataFrame(expenses, columns=["ID", "Date", "Amount", "Category", "Description"]) #converts database to table

    st.header("Expense History")
    st.dataframe(df) #shows interactive table in streamlite
    st.metric("Total Expense", f"₹{df.Amount.sum()}")
    st.subheader("Category Wise")
    st.bar_chart(df.groupby("Category", as_index=False)["Amount"].sum())

    # SEARCH
    st.header("Search Expense")
    query = st.text_input( "Search date/category")

    if query:
        result = df[
            df.Date.str.contains(query) | df.Category.str.contains(query,case=False)] #it shows data if any one get matched
        st.dataframe(result)
        st.metric("Selected Total",f"₹{result.Amount.sum()}")

else:
    st.write("No expenses added")