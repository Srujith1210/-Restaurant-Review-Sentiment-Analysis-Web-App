# ==============================
# Restaurant Review Sentiment App
# ==============================

import streamlit as st
import pickle
import re
import nltk

from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

# Download stopwords (only first time)
nltk.download('stopwords')

# Load saved model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

ps = PorterStemmer()
stop_words = set(stopwords.words('english'))

# ------------------------------
# Text Cleaning Function
# ------------------------------
def clean_text(text):
    text = re.sub('[^a-zA-Z]', ' ', text)
    text = text.lower().split()
    text = [ps.stem(word) for word in text if word not in stop_words]
    return ' '.join(text)

# ------------------------------
# Streamlit UI
# ------------------------------
st.set_page_config(page_title="Restaurant Sentiment Analyzer", page_icon="🍽️")

st.title("🍽️ Restaurant Review Sentiment Analysis")
st.write("Enter a restaurant review below to check whether it is Positive or Negative.")

review = st.text_area("✍️ Write your review here:")

if st.button("Predict Sentiment"):

    if review.strip() == "":
        st.warning("Please enter a review first.")
    else:
        cleaned_review = clean_text(review)
        vector = vectorizer.transform([cleaned_review]).toarray()
        prediction = model.predict(vector)

        if prediction[0] == 1:
            st.success("😊 Positive Review")
        else:
            st.error("😡 Negative Review")
