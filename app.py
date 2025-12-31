import streamlit as st 
import re

def clean_text_safe(text):
    text = str(text).lower()
    text = re.sub(r'<[^>]+>', '', text)
    text = re.sub(r'https\S+', '', text)
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', '', text)
    return text.strip

important_keywords = [
    'job','internship','application','interview',
    'resume','shortlisted','deadline','offer letter'
]

promo_keywords = [
    'sale','discount','offer','deal','buy',
    'shop','limited','price'
]

def auto_labels(text):
    if not text or not isinstance(text, str):
        return "No input provided"
    text = text.lower()
    if any(word in text for word in important_keywords):
        return "Important"
    if any(word in text for word in promo_keywords):
        return "Promotional"
    return "Uncertain"

st.title("Email Classifier - Your one step solution to analyze your emails")

st.write(
    "We recieve hunderds of emails everyday, some are important and some are just promotional and it gets difficult for us to distinguish but the important emails and rest of the emails"
    "An email analyses application into this tool analyzes email content using text analysis and rule-based classigication"
)

email_input = st.text_area(
    "Paste your mail here: ", 
    height = 200
)

if st.button("Analyze Email"):
    if not email_input.strip():
        st.warning("Please paste an email before clicking Analyze.")
    else: 
        cleaned = clean_text_safe(email_input)
        label = auto_labels(cleaned)
        word_count = len(cleaned.split())
        st.subheader("Analysis Result")
        st.write(f"**Predicted Category: **{label}")
        st.write(f"**Word Count: ** {word_count}")

    if label == "Uncertain":
        st.info(
            "This email could not be confidently classified"
            "using rule based logic"
        )
    
st.markdown("---")
st.caption(
    "⚠️ This is a rule-based prototype. "
    "Machine learning performance is limited due to small labeled data."
)