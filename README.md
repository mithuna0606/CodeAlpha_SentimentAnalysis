# CodeAlpha Sentiment Analysis – Task 4

This project is completed as part of the **CodeAlpha Data Analytics Internship**.
The objective of this task is to perform **Sentiment Analysis** on textual data
using Python and Natural Language Processing (NLP) techniques.

---

## 📌 Task Objective

The main goals of this task are:
- To analyze text data and determine emotional tone
- To classify text into **Positive**, **Negative**, or **Neutral** sentiments
- To understand the basics of Natural Language Processing (NLP)
- To generate sentiment-based insights from real-world data

---

## 📂 Dataset Description

The dataset used for this task is **quotes_data.csv**, which was created during
**Task 1 – Web Scraping**.

### Dataset Columns:
- **Quote** – Textual quote content
- **Author** – Author of the quote

The output dataset includes an additional column:
- **Sentiment** – Classified sentiment of each quote
  - Positive
  - Negative
  - Neutral

---

## 🛠️ Tools & Technologies Used

- **Python 3.12**
- **Pandas** – for data handling and CSV operations
- **NLTK (Natural Language Toolkit)** – for sentiment analysis
- **VADER Sentiment Analyzer** – for determining sentiment polarity

---

## 📁 Project Structure

CodeAlpha_SentimentAnalysis/
│
├── sentiment.py
├── quotes_data.csv
├── quotes_sentiment.csv
└── README.md

- `sentiment.py` → Python script for sentiment analysis  
- `quotes_data.csv` → Input dataset  
- `quotes_sentiment.csv` → Output file with sentiment labels  
- `README.md` → Project documentation  

---

## ⚙️ Methodology

1. Loaded the dataset using Pandas
2. Initialized the VADER Sentiment Analyzer from NLTK
3. Calculated sentiment polarity scores for each quote
4. Classified quotes based on compound score:
   - Score ≥ 0.05 → Positive
   - Score ≤ -0.05 → Negative
   - Otherwise → Neutral
5. Stored the sentiment results in a new CSV file

---

## ▶️ How to Run the Project

1. Install required libraries:

2. Download VADER sentiment data (one-time setup):
python

import nltk
nltk.download('vader_lexicon')
exit()

3. Navigate to the project folder:

4. Run the script:
python sentiment.py

---

## 📊 Output

- A new file named **quotes_sentiment.csv** is generated
- Each quote is labeled as Positive, Negative, or Neutral
- The results can be used for further analysis or visualization

---

## 📈 Insights

- Most quotes express neutral or positive sentiment
- A smaller portion of quotes show negative emotional tone
- Sentiment analysis helps in understanding overall emotional patterns in text data

---

## ✅ Task Status

- Task Name: Sentiment Analysis  
- Task Number: Task 4  
- Status: **Completed Successfully**

---

## 🙌 Acknowledgement

This project was completed as part of the **CodeAlpha Data Analytics Internship Program**.
It provided hands-on experience in text analysis and natural language processing
using Python.

---

## 🔗 Repository Name


---

## 📊 Output

- A new file named **quotes_sentiment.csv** is generated
- Each quote is labeled as Positive, Negative, or Neutral
- The results can be used for further analysis or visualization

---

## 📈 Insights

- Most quotes express neutral or positive sentiment
- A smaller portion of quotes show negative emotional tone
- Sentiment analysis helps in understanding overall emotional patterns in text data

---

## ✅ Task Status

- Task Name: Sentiment Analysis  
- Task Number: Task 4  
- Status: **Completed Successfully**

---

## 🙌 Acknowledgement

This project was completed as part of the **CodeAlpha Data Analytics Internship Program**.
It provided hands-on experience in text analysis and natural language processing
using Python.

---