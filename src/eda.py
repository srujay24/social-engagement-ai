import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/social_posts.csv")

print("===== First 5 Rows =====")
print(df.head())

print("\n===== Dataset Information =====")
print(df.info())

print("\n===== Statistical Summary =====")
print(df.describe())

print("\n===== Missing Values =====")
print(df.isnull().sum())