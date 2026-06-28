import pandas as pd

df = pd.read_csv("data/cleaned/processed_data.csv")

# Viral if likes are greater than 600
df["viral"] = (df["likes"] > 600).astype(int)

df.to_csv(
    "data/cleaned/viral_data.csv",
    index=False
)

print(df[["likes", "viral"]].head())