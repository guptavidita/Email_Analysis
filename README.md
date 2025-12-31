📧 Email Importance Analysis  
*From Raw Inbox Data to Actionable Insights*

---

🚀 Project Overview
This project explores how **unstructured, real-world email data** can be analyzed to understand inbox behavior and explore methods for prioritizing important emails.

Using emails extracted from my personal Gmail account, the project focuses primarily on **data analysis, text preprocessing, and weak supervision**, with a **prototype machine learning model** and an **interactive Streamlit application** to demonstrate results.

> ⚠️ This is an analysis-first project.  
> The emphasis is on **understanding data limitations and making informed decisions**, not forcing high-accuracy machine learning.

---

🧩 Problem Statement
Modern inboxes are flooded with emails every day — job updates, internships, alerts, promotions, marketing campaigns, and more.  
This makes it difficult for users to quickly identify **important emails** while filtering out **low-priority promotional content**.

🎯 Project Goals
- Analyze real, unstructured email data  
- Identify patterns that differentiate important and promotional emails  
- Explore automated labeling strategies  
- Evaluate the feasibility of machine learning under data constraints  

---

📥 Data Extraction

🔐 Data Source
- Real emails from my **personal Gmail account**
- Extracted programmatically using the **Gmail API**

⚙️ Gmail API Setup
- Created a Google Cloud project  
- Enabled Gmail API  
- Configured OAuth 2.0 authentication  
- Granted **read-only access (`gmail.readonly`)** to ensure data safety  

🔑 Authentication
- OAuth-based authentication
- Access restricted to the authenticated user
- No passwords stored or shared at any point

📡 Fetching Emails
- Retrieved recent email message IDs from the inbox
- Fetched metadata and content for each message

🧾 Extracting Email Content
- Subject extracted from email headers
- Body extracted from message payload
- Base64 decoding applied to convert content into readable text
- Both **plain text and HTML-based emails** handled

🗂 Dataset Creation
- Extracted data stored in a structured format
- Saved as `raw_emails.csv`

**Dataset Columns**
- `subject`
- `body`

This file serves as the **raw dataset** for all downstream analysis.

---

🧹 Data Cleaning & Preprocessing
- Combined subject and body into a unified text field
- Removed HTML tags using regex
- Removed URLs, special characters, and extra whitespace
- Preserved word boundaries for accurate analysis
- Engineered additional features:
  - Word count
  - Subject length
  - Keyword presence

---

📊 Exploratory Data Analysis (EDA)

EDA was performed to understand inbox composition and textual patterns.

🔍 Key Analyses
- Distribution of email lengths
- Word count comparison between categories
- Keyword frequency analysis
- Subject line behavior and formatting

💡 Key Insights
- Promotional emails are **significantly longer** and often HTML-heavy  
- Important emails are **short, concise, and direct**  
- Distinct vocabulary patterns exist between email types  

EDA validated that **email prioritization is a meaningful and solvable problem**.

---

🏷 Labeling Strategy: Weak Supervision
The dataset was **unlabeled**, making supervised learning challenging.

To address this:
- Implemented a **rule-based weak supervision approach**
- Emails auto-labeled using domain-specific keywords  
  - **Important**: job, internship, interview, application, deadline  
  - **Promotional**: sale, discount, offer, deal, buy  
- Ambiguous emails labeled as `-1` (uncertain)

This reduced manual effort but resulted in a **small confidently labeled subset**.

---

🤖 Machine Learning Prototype

📌 Model Choice: Naive Bayes
A Naive Bayes classifier was selected because:
- It performs well on text classification tasks
- It is computationally efficient
- It works effectively with TF-IDF features
- It is a standard baseline for email and spam classification

🛠 Feature Engineering
- TF-IDF vectorization applied to cleaned text
- Unigrams and bigrams used to capture context

📉 Results & Observations
- Model performance was **unstable** due to limited labeled data
- Accuracy varied significantly across splits
- Highlighted a key lesson:  
  Machine learning performance is limited by data quality and quantity

---

🌐 Streamlit Application
For the first time, a Streamlit web app was built to present the project interactively.

✨ App Features
- Paste an email for analysis
- Automatic text cleaning
- Rule-based importance classification
- Word count display
- Clear indication of uncertain predictions

The app serves as a **demonstration tool**, not a production system.

---

⚠️ Limitations
- Small dataset size
- Unstructured and unlabeled data
- Manual labeling is not scalable
- Automated labeling introduces noise
- ML model is a prototype, not production-ready

---

🧠 Key Learnings
- Real-world data is messy and imperfect
- EDA is essential before applying ML
- Weak supervision is useful but limited
- High accuracy is meaningless without sufficient data
- Honest analysis matters more than forcing a model

---

🧰 Tools & Technologies
- Python  
- Pandas, NumPy  
- Regular Expressions (Regex)  
- Scikit-learn  
- Gmail API  
- Streamlit  
- Git & GitHub  

---

🔮 Future Work
- Expand dataset with more labeled emails
- Introduce human-in-the-loop labeling
- Explore semi-supervised learning
- Enhance Streamlit app with visual analytics
- Deploy the application for broader testing

---

🧾 Conclusion
This project demonstrates an end-to-end workflow for analyzing unstructured email data — from extraction and preprocessing to insight generation and prototype modeling. While machine learning performance was constrained by data limitations, the project highlights the importance of **data understanding, transparency, and ethical decision-making** in applied data science.

---

