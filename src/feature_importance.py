import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("data/cleaned/viral_data.csv")

X = df[
    [
        "shares",
        "saves",
        "comments",
        "views",
        "engagement_rate"
    ]
]

y = df["viral"]

model = RandomForestClassifier()

model.fit(X, y)

importance = model.feature_importances_

plt.figure(figsize=(8,5))

plt.bar(
    X.columns,
    importance
)

plt.xlabel("Features")
plt.ylabel("Importance")
plt.title("Feature Importance")

plt.show()