import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned/processed_data.csv")

plt.figure(figsize=(8,5))

plt.hist(df["engagement_rate"], bins=20)

plt.xlabel("Engagement Rate")
plt.ylabel("Number of Posts")
plt.title("Engagement Rate Distribution")

plt.show()