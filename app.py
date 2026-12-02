import streamlit as st
import joblib
import re

st.set_page_config(
    page_title="Spam Detection",
    page_icon="📩"
)

model = joblib.load("model.pkl")
tfidf = joblib.load("vectorizer.pkl")


def clean_text(text):

    text = text.lower()

    text = re.sub(r'[^a-zA-Z\s]', '', text)

    text = re.sub(r'\s+', ' ', text)

    return text.strip()


st.title("📩 SMS Spam Detection")

st.write(
    "Enter your SMS message to check whether it is Spam or Ham."
)

message = st.text_area("Enter your message:")

if st.button("Predict"):

    if message.strip():

        cleaned_message = clean_text(message)

        vector = tfidf.transform([cleaned_message])

        prediction = model.predict(vector)

        if prediction[0] == 1:

            st.error("🚨 This is a Spam Message!")

        else:

            st.success("✅ This is a Genuine Message (Ham).")

    else:

        st.warning("Please enter a message.")