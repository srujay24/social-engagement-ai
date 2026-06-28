import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Get project root folder
base_dir = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

# CSV file path
file_path = os.path.join(
    base_dir,
    "data",
    "cleaned",
    "processed_data.csv"
)

# Read dataset
df = pd.read_csv(file_path)

# Select numerical columns
columns = [
    "likes",
    "shares",
    "comments",
    "saves",
    "views",
    "engagement_rate"
]

correlation = df[columns].corr()

# Plot heatmap
plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.show()