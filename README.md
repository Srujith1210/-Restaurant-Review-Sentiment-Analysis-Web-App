🍽️ Restaurant Review Sentiment Analysis Web App
📌 Project Overview

This project is an end-to-end Natural Language Processing (NLP) application that classifies restaurant reviews as Positive 👍 or Negative 👎 using Machine Learning.

The application processes raw customer review text, converts it into numerical features, applies trained ML models, and provides real-time sentiment predictions through an interactive Streamlit web interface.

🚀 Features

Text preprocessing using NLTK

Tokenization

Stopword removal

Stemming

Feature extraction using:

CountVectorizer (Bag of Words)

TF-IDF (comparison)

Trained and compared multiple ML models:

Logistic Regression

Naive Bayes

Support Vector Machine (SVM)

Decision Tree

Model evaluation using:

Accuracy

Confusion Matrix

Precision

Recall

F1-Score

Real-time sentiment prediction via Streamlit

Model deployment using Pickle

🛠️ Tech Stack

Python

Pandas

NumPy

NLTK

Scikit-learn

Streamlit

Pickle

📊 Model Performance

The best-performing model (Logistic Regression) achieved approximately 75% accuracy on the test dataset.

🧠 Project Workflow

Data Cleaning & Text Preprocessing

Feature Engineering (BoW / TF-IDF)

Model Training & Comparison

Model Evaluation

Deployment using Streamlit

💡 Use Case

This application can help businesses:

Analyze customer feedback

Understand public sentiment

Improve service quality

Make data-driven decisions

▶️ How to Run the Project
pip install -r requirements.txt
streamlit run app.py
