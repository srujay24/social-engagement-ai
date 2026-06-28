import pandas as pd
from scipy.stats import ttest_ind

df = pd.read_csv("data/cleaned/viral_data.csv")

group_a = df[df["video_length"] <= 50]["likes"]
group_b = df[df["video_length"] > 50]["likes"]

t_stat, p_value = ttest_ind(group_a, group_b)

print("T-Statistic:", round(t_stat, 3))
print("P-Value:", round(p_value, 5))

if p_value < 0.05:
    print("Significant difference found.")
else:
    print("No significant difference found.")