import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned/comments_sentiment.csv")

sentiment_counts = df["sentiment"].value_counts()

plt.figure(figsize=(8, 6))

plt.bar(
    sentiment_counts.index,
    sentiment_counts.values
)

plt.xlabel("Sentiment")
plt.ylabel("Number of Comments")
plt.title("Sentiment Analysis Results")

for i, value in enumerate(sentiment_counts.values):
    plt.text(i, value + 0.5, str(value), ha="center")

plt.tight_layout()
plt.show()