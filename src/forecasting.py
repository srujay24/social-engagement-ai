import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned/viral_data.csv")

best_time = df.groupby("post_time")["likes"].mean()

plt.figure(figsize=(10,5))

best_time.plot(marker="o")

plt.xlabel("Post Time")
plt.ylabel("Average Likes")
plt.title("Best Time to Post Content")

plt.grid(True)

plt.tight_layout()

plt.show()