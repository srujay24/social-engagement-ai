import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/raw/social_posts.csv")

plt.figure(figsize=(8,5))
plt.bar(df["topic"], df["likes"])

plt.xlabel("Topic")
plt.ylabel("Likes")
plt.title("Likes by Topic")
plt.xticks(rotation=45)

plt.show()