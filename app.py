import streamlit as st
import joblib
import re
import string
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
model=joblib.load("best_ticket_model.pkl")
vectorizer=joblib.load("best_vectorizer.pkl")
stopwords = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

def clean_text(text):
    text=text.lower()
    text=re.sub('[^a-zA-Z]',' ',text)
    text = text.translate(str.maketrans('','',string.punctuation))
    words = text.split()
    words = [w for w in words if w not in stopwords]
    return " ".join(words)
st.title("Retail Customer support Ticket Classifier")
st.write("Enter a customer support ticket and get the category")
user_input = st.text_area("Enter ticket text")
if st.button("Submit"):
    if user_input.strip() == " ":
        st.warning("Please enter a ticket text")
    else:
        clean_text = clean_text(user_input)
        vector_input = vectorizer.transform([clean_text])
        prediction = model.predict(vector_input)[0]
        st.success(f"The customer's ticket is {prediction}")
        with st.expander("see cleaned text"):
            st.write(f"The customer's ticket is {clean_text}")


