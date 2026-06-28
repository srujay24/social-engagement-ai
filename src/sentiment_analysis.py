import pandas as pd
from textblob import TextBlob

df = pd.read_csv("data/raw/comments.csv")

sentiments = []

for comment in df["comment"]:
    polarity = TextBlob(comment).sentiment.polarity

    if polarity > 0.3:
        sentiments.append("Motivational")
    elif polarity > 0:
        sentiments.append("Relatable")
    else:
        sentiments.append("Neutral")

df["sentiment"] = sentiments

df.to_csv(
    "data/cleaned/comments_sentiment.csv",
    index=False
)

print(df.head(10))