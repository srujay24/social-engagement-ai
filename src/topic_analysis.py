import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned/processed_data.csv")

topic_likes = df.groupby("topic")["likes"].mean()

plt.figure(figsize=(8,5))
topic_likes.plot(kind="bar")

plt.title("Average Likes by Topic")
plt.xlabel("Topic")
plt.ylabel("Average Likes")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()