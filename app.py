#app.py


import streamlit as st
import pandas as pd

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression

# -----------------------------
# Training Data
# -----------------------------

reviews = [

    # Positive Reviews
    "this app is amazing",
    "i love this product",
    "best experience ever",
    "this is great",
    "excellent application",
    "very good experience",
    "fast and smooth app",
    "awesome service",
    "easy to use",
    "fantastic design",
    "highly recommended",
    "very useful app",
    "customer service is excellent",
    "works perfectly",
    "super fast performance",

    # Negative Reviews
    "this app is terrible",
    "worst app ever",
    "i hate this app",
    "bad experience",
    "very poor service",
    "the app keeps crashing",
    "too many bugs",
    "slow and frustrating",
    "app is not working",
    "very disappointing",
    "waste of money",
    "customer support is horrible",
    "crashing all the time",
    "very bad performance",
    "refund process is terrible",
    "pathetic",
    "nonsense"
    
]

labels = [

    # Positive Labels
    1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,

    # Negative Labels
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
]

# -----------------------------
# NLP Vectorization
# -----------------------------

vectorizer = CountVectorizer(ngram_range=(1,2))

X = vectorizer.fit_transform(reviews)

# -----------------------------
# Train AI Model
# -----------------------------

model = LogisticRegression()

model.fit(X, labels)

# -----------------------------
# Streamlit Dashboard
# -----------------------------

st.title("AI Review Sentiment Dashboard")

st.write("Analyze customer reviews using NLP + Machine Learning")

# User Input
review = st.text_area("Enter a review")

# Prediction Button
if st.button("Analyze"):

    review_vector = vectorizer.transform([review])

    prediction = model.predict(review_vector)[0]

    probability = model.predict_proba(review_vector)

    positive_score = probability[0][1]
    negative_score = probability[0][0]

    # Show Result
    if prediction == 1:
        st.success("Positive Review 😀")

    else:
        st.error("Negative Review 😡")

    # Confidence Scores
    st.subheader("Prediction Confidence")

    st.write(f"Positive Score: {positive_score:.2f}")
    st.write(f"Negative Score: {negative_score:.2f}")

# -----------------------------
# Show Learned Vocabulary
# -----------------------------

st.subheader("Words Learned By The AI Model")

words = vectorizer.get_feature_names_out()

df_words = pd.DataFrame(words, columns=["Vocabulary"])

st.dataframe(df_words)