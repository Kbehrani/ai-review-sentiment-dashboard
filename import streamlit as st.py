import streamlit as st

st.title("AI Review Dashboard")

review = st.text_area("Enter a review")

if st.button("Analyze"):
    st.write("Review entered:")
    st.write(review)