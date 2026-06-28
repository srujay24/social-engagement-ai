import pandas as pd
import random

topics = [
    "Social Anxiety",
    "Career Stress",
    "Student Life",
    "Motivation",
    "Relationships",
    "Mental Health",
    "Study Pressure"
]

data = []

for i in range(1, 1001):
    topic = random.choice(topics)

    likes = random.randint(100, 1000)
    shares = random.randint(10, 200)
    saves = random.randint(5, 150)
    comments = random.randint(10, 100)
    views = random.randint(1000, 10000)
    video_length = random.randint(20, 90)

    hour = random.randint(6, 22)
    post_time = f"{hour}:00"

    data.append([
        i,
        topic,
        likes,
        shares,
        saves,
        comments,
        views,
        video_length,
        post_time
    ])

df = pd.DataFrame(
    data,
    columns=[
        "post_id",
        "topic",
        "likes",
        "shares",
        "saves",
        "comments",
        "views",
        "video_length",
        "post_time"
    ]
)

df.to_csv("data/raw/social_posts_large.csv", index=False)

print("Dataset created successfully!")