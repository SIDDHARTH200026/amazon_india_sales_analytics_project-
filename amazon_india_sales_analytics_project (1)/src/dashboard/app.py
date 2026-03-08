
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Amazon India Sales Analytics Dashboard")

df = pd.read_csv("data/cleaned/clean_transactions.csv")

st.metric("Total Revenue", int(df['final_amount_inr'].sum()))
st.metric("Total Orders", len(df))

revenue = df.groupby("order_year")["final_amount_inr"].sum()

fig, ax = plt.subplots()
revenue.plot(ax=ax)
ax.set_title("Yearly Revenue Trend")

st.pyplot(fig)

category = df.groupby("category")["final_amount_inr"].sum().sort_values()

fig2, ax2 = plt.subplots()
category.plot(kind="barh", ax=ax2)
ax2.set_title("Category Revenue")

st.pyplot(fig2)
