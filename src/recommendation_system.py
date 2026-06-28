import pandas as pd

df = pd.read_csv("data/cleaned/viral_data.csv")

recommendations = (
    df.groupby("topic")["engagement_rate"]
    .mean()
    .sort_values(ascending=False)
)

print("Top Recommended Topics:")
print(recommendations)