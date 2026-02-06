import pandas as pd
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# Load dataset
df = pd.read_csv("quotes_data.csv")

# Initialize sentiment analyzer
sia = SentimentIntensityAnalyzer()

# Function to get sentiment
def get_sentiment(text):
    score = sia.polarity_scores(text)['compound']
    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    else:
        return "Neutral"

# Apply sentiment analysis
df['Sentiment'] = df['Quote'].apply(get_sentiment)

# Save output
df.to_csv("quotes_sentiment.csv", index=False)

print("Sentiment Analysis Completed Successfully!")
