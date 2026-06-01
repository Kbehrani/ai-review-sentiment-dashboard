import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Sales Dashboard", layout="wide")

MONTHS = ["Jan", "Feb", "Mar", "Apr"]
SALES = [100, 200, 150, 300]

df = pd.DataFrame({"Month": MONTHS, "Sales": SALES})

st.title("AI Generated Sales Dashboard")
st.dataframe(df, use_container_width=True)

fig, ax = plt.subplots()
ax.bar(df["Month"], df["Sales"])
ax.set_xlabel("Month")
ax.set_ylabel("Sales")
st.pyplot(fig)
