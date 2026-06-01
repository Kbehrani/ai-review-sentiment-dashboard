import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from faker import Faker
from datetime import datetime, timedelta

st.set_page_config(page_title="Compromised Cards Intelligence Dashboard", layout="wide")

fake = Faker()

# -----------------------------
# Generate Synthetic Data
# -----------------------------
@st.cache_data
def generate_data(n=1000):
    np.random.seed(42)

    merchants = [
        "QuickMart", "FuelPoint", "Urban Eats", "ShopMax", "TravelNow",
        "GiftCardHub", "LuxuryBuy", "OnlineDeals", "Metro Grocery", "FoodExpress"
    ]

    mcc_codes = [5411, 5812, 5541, 5999, 5311, 4722, 5947]
    compromise_sources = ["Dark Web", "Merchant Breach", "Phishing", "Skimming", "Unknown"]
    statuses = ["Confirmed Fraud", "Suspected", "Blocked", "Under Review"]
    card_types = ["Credit", "Debit"]
    regions = ["NY", "NJ", "CA", "TX", "FL", "IL", "GA"]

    data = []

    for i in range(n):
        date = datetime.today() - timedelta(days=np.random.randint(0, 90))
        fraud_amount = round(np.random.exponential(scale=250), 2)

        data.append({
            "card_id": f"CARD-{100000+i}",
            "customer_id": f"CUST-{np.random.randint(1000,9999)}",
            "merchant": np.random.choice(merchants),
            "mcc_code": np.random.choice(mcc_codes),
            "region": np.random.choice(regions),
            "card_type": np.random.choice(card_types),
            "compromise_source": np.random.choice(compromise_sources),
            "status": np.random.choice(statuses, p=[0.35, 0.30, 0.20, 0.15]),
            "fraud_amount": fraud_amount,
            "transaction_count": np.random.randint(1, 12),
            "risk_score": np.random.randint(20, 100),
            "compromise_date": date.date()
        })

    return pd.DataFrame(data)

df = generate_data()

# -----------------------------
# Title
# -----------------------------
st.title("Compromised Cards Intelligence Dashboard")
st.caption("Synthetic fraud analytics dashboard built with Streamlit")

# -----------------------------
# Sidebar Filters
# -----------------------------
st.sidebar.header("Investigation Filters")

selected_status = st.sidebar.multiselect(
    "Status",
    options=df["status"].unique(),
    default=df["status"].unique()
)

selected_source = st.sidebar.multiselect(
    "Compromise Source",
    options=df["compromise_source"].unique(),
    default=df["compromise_source"].unique()
)

selected_region = st.sidebar.multiselect(
    "Region",
    options=df["region"].unique(),
    default=df["region"].unique()
)

risk_threshold = st.sidebar.slider(
    "Minimum Risk Score",
    min_value=0,
    max_value=100,
    value=50
)

filtered_df = df[
    (df["status"].isin(selected_status)) &
    (df["compromise_source"].isin(selected_source)) &
    (df["region"].isin(selected_region)) &
    (df["risk_score"] >= risk_threshold)
]

# -----------------------------
# KPI Cards
# -----------------------------
total_cards = filtered_df["card_id"].nunique()
total_fraud = filtered_df["fraud_amount"].sum()
avg_risk = filtered_df["risk_score"].mean()
confirmed_cases = filtered_df[filtered_df["status"] == "Confirmed Fraud"].shape[0]

col1, col2, col3, col4 = st.columns(4)

col1.metric("Compromised Cards", f"{total_cards:,}")
col2.metric("Total Fraud Exposure", f"${total_fraud:,.2f}")
col3.metric("Average Risk Score", f"{avg_risk:.1f}")
col4.metric("Confirmed Fraud Cases", f"{confirmed_cases:,}")

st.divider()

# -----------------------------
# Charts
# -----------------------------
col5, col6 = st.columns(2)

with col5:
    st.subheader("Fraud Exposure by Merchant")
    merchant_chart = filtered_df.groupby("merchant")["fraud_amount"].sum().reset_index()
    fig = px.bar(
        merchant_chart.sort_values("fraud_amount", ascending=False),
        x="merchant",
        y="fraud_amount",
        title="Top Merchants by Fraud Exposure"
    )
    st.plotly_chart(fig, use_container_width=True)

with col6:
    st.subheader("Compromise Source Breakdown")
    source_chart = filtered_df["compromise_source"].value_counts().reset_index()
    source_chart.columns = ["compromise_source", "count"]
    fig = px.pie(
        source_chart,
        names="compromise_source",
        values="count",
        title="Compromise Source Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)

col7, col8 = st.columns(2)

with col7:
    st.subheader("Risk Score by MCC Code")
    fig = px.box(
        filtered_df,
        x="mcc_code",
        y="risk_score",
        title="Risk Distribution by Merchant Category"
    )
    st.plotly_chart(fig, use_container_width=True)

with col8:
    st.subheader("Fraud Trend Over Time")
    trend = filtered_df.groupby("compromise_date")["fraud_amount"].sum().reset_index()
    fig = px.line(
        trend,
        x="compromise_date",
        y="fraud_amount",
        title="Daily Fraud Exposure Trend"
    )
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# -----------------------------
# High Risk Cases
# -----------------------------
st.subheader("High-Risk Compromised Cards")

high_risk = filtered_df.sort_values("risk_score", ascending=False).head(20)

st.dataframe(
    high_risk,
    use_container_width=True
)

# -----------------------------
# Simple AI-Style Insight Summary
# -----------------------------
st.subheader("Interactive Investigation Takeaway")

if not filtered_df.empty:
    total_cards = filtered_df["card_id"].nunique()
    total_fraud = filtered_df["fraud_amount"].sum()
    avg_risk = filtered_df["risk_score"].mean()

    top_merchant = filtered_df.groupby("merchant")["fraud_amount"].sum().idxmax()
    top_merchant_amount = filtered_df.groupby("merchant")["fraud_amount"].sum().max()

    top_source = filtered_df["compromise_source"].value_counts().idxmax()
    top_region = filtered_df["region"].value_counts().idxmax()

    high_risk_count = filtered_df[filtered_df["risk_score"] >= 80].shape[0]

    if avg_risk >= 80:
        risk_level = "CRITICAL"
    elif avg_risk >= 65:
        risk_level = "HIGH"
    elif avg_risk >= 50:
        risk_level = "MODERATE"
    else:
        risk_level = "LOW"

    st.info(f"""
    **Current Investigation View:**  
    Based on the selected filters, there are **{total_cards:,} compromised cards**
    with total fraud exposure of **${total_fraud:,.2f}**.

    **Primary Risk Signal:**  
    The highest fraud exposure is concentrated around **{top_merchant}**
    with approximately **${top_merchant_amount:,.2f}** in exposure.

    **Likely Investigation Priority:**  
    The dominant compromise source is **{top_source}**, with the highest activity
    observed in **{top_region}**.

    **Risk Assessment:**  
    Average risk score is **{avg_risk:.1f}**, placing this filtered population
    in the **{risk_level}** risk category.

    **Recommended Action:**  
    Prioritize the **{high_risk_count:,} high-risk cards** with scores above 80,
    especially those connected to **{top_merchant}** and **{top_source}**.
    """)
else:
    st.warning("No records match the selected filters. Adjust filters to broaden the investigation.")

    st.divider()
st.subheader("Fraud Analytics Chatbot")

user_question = st.chat_input("Ask a question about the current dashboard data...")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

def answer_question(question, data):
    q = question.lower()

    if data.empty:
        return "No data is available for the current filters."

    if "top merchant" in q or "highest merchant" in q:
        top_merchant = data.groupby("merchant")["fraud_amount"].sum().idxmax()
        amount = data.groupby("merchant")["fraud_amount"].sum().max()
        return f"The top merchant by fraud exposure is **{top_merchant}** with **${amount:,.2f}**."

    elif "total fraud" in q or "fraud exposure" in q:
        total = data["fraud_amount"].sum()
        return f"The total fraud exposure for the current filtered view is **${total:,.2f}**."

    elif "high risk" in q:
        count = data[data["risk_score"] >= 80].shape[0]
        return f"There are **{count} high-risk cards** with risk scores above 80."

    elif "region" in q:
        top_region = data["region"].value_counts().idxmax()
        return f"The region with the highest compromised-card activity is **{top_region}**."

    elif "source" in q or "compromise" in q:
        top_source = data["compromise_source"].value_counts().idxmax()
        return f"The most common compromise source is **{top_source}**."

    elif "average risk" in q or "risk score" in q:
        avg_risk = data["risk_score"].mean()
        return f"The average risk score for the current filtered data is **{avg_risk:.1f}**."

    else:
        return """
I can currently answer questions like:

- What is the top merchant?
- What is the total fraud exposure?
- How many high-risk cards are there?
- Which region has the most activity?
- What is the top compromise source?
- What is the average risk score?
"""

if user_question:
    st.session_state.chat_history.append({
        "role": "user",
        "content": user_question
    })

    answer = answer_question(user_question, filtered_df)

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()