import pandas as pd
import os

# Create folder if it doesn't exist
os.makedirs("data/cleaned", exist_ok=True)

# Read dataset
df = pd.read_csv("data/raw/social_posts_large.csv")

# Calculate engagement rate
df["engagement_rate"] = (
    (df["likes"] +
     df["shares"] +
     df["saves"] +
     df["comments"])
    / df["views"]
) * 100

# Save file
df.to_csv("data/cleaned/processed_data.csv", index=False)

print("File saved successfully!")
print(df.head())