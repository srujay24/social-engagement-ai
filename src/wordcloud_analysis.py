import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# Read comments
df = pd.read_csv("data/raw/comments.csv")

# Combine all comments
text = " ".join(df["comment"])

# Generate word cloud
wordcloud = WordCloud(
    width=1000,
    height=500,
    background_color="white"
).generate(text)

# Display
plt.figure(figsize=(10,5))
plt.imshow(wordcloud)
plt.axis("off")
plt.title("Comment Word Cloud")

plt.show()