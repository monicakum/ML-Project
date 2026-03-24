 Retail Customer Support Ticket Classification
 Project Overview
 This project is an NLP-based machine learning system that classifies customer support tickets into categories like Billing, Delivery, Technical, and Account issues.
 Features
 Text preprocessing (lowercase, stopwords removal, lemmatization)
- Feature extraction using BOW and TF-IDF
- Multiple ML models:
  - Logistic Regression
  - Naive Bayes
  - SVM
  - Random Forest
- Model comparison using Accuracy and F1 Score
- Deployment using Streamlit
# 📌 Retail Customer Support Ticket Classification

** Project Overview **
This project is an NLP-based machine learning system that classifies customer support tickets into categories like Billing, Delivery, Technical, and Account issues.

**Features**
- Text preprocessing (lowercase, stopwords removal, lemmatization)
- Feature extraction using BOW and TF-IDF
- Multiple ML models:
  - Logistic Regression
  - Naive Bayes
  - SVM
  - Random Forest
- Model comparison using Accuracy and F1 Score
- Deployment using Streamlit

**Best Model**
TF-IDF + Logistic Regression performed best with high accuracy.

**How to Run the Project**
Step 1: Install dependencies
pip install -r requirements.txt

**Run Streamlit app**
streamlit run app.py

**Files in Project**
ticket_classification.ipynb → Model building
app.py → Streamlit UI
best_ticket_model.pkl → Trained model
best_vectorizer.pkl → TF-IDF vectorizer
requirements.txt → Dependencies

Input
I am not able to login into my account

Output 
Technical


