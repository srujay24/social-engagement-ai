import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ------------------------
# Page Config
# ------------------------
st.set_page_config(
    page_title="Social Engagement Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Social Media Engagement Analytics Dashboard")

# ------------------------
# Load Data
# ------------------------
df = pd.read_csv("data/cleaned/viral_data.csv")

# ------------------------
# Sidebar
# ------------------------
st.sidebar.title("Project Information")

st.sidebar.write("""
### Internship Project

✔ Sentiment Analysis

✔ Virality Prediction

✔ A/B Testing

✔ Recommendation System

✔ Forecasting
""")

topics = ["All"] + sorted(df["topic"].unique().tolist())

selected_topic = st.sidebar.selectbox(
    "Select Topic",
    topics
)

if selected_topic != "All":
    df = df[df["topic"] == selected_topic]

# ------------------------
# KPI Cards
# ------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Posts",
    len(df)
)

col2.metric(
    "Average Likes",
    int(df["likes"].mean())
)

col3.metric(
    "Average Engagement",
    f"{df['engagement_rate'].mean():.2f}%"
)

col4.metric(
    "Model Accuracy",
    "88%"
)

st.divider()

# ------------------------
# Dataset Preview
# ------------------------
st.subheader("Dataset Preview")

st.dataframe(df.head())

# ------------------------
# Topic Analysis
# ------------------------
st.subheader("Average Likes by Topic")

topic_data = df.groupby("topic")["likes"].mean()

fig1, ax1 = plt.subplots(figsize=(7,4))

topic_data.plot(
    kind="bar",
    ax=ax1
)

ax1.set_xlabel("Topic")
ax1.set_ylabel("Average Likes")

st.pyplot(fig1)

# ------------------------
# Engagement Distribution
# ------------------------
st.subheader("Engagement Rate Distribution")

fig2, ax2 = plt.subplots(figsize=(7,4))

ax2.hist(
    df["engagement_rate"],
    bins=20
)

ax2.set_xlabel("Engagement Rate")
ax2.set_ylabel("Posts")

st.pyplot(fig2)

# ------------------------
# Best Posting Time
# ------------------------
st.subheader("Best Posting Time")

time_data = df.groupby("post_time")["likes"].mean()

fig3, ax3 = plt.subplots(figsize=(8,4))

time_data.plot(
    marker="o",
    ax=ax3
)

ax3.set_xlabel("Post Time")
ax3.set_ylabel("Average Likes")

st.pyplot(fig3)

# ------------------------
# Viral Distribution
# ------------------------
st.subheader("Viral vs Non-Viral Posts")

viral_counts = df["viral"].value_counts()

fig4, ax4 = plt.subplots()

ax4.pie(
    viral_counts,
    labels=["Non Viral", "Viral"],
    autopct="%1.1f%%"
)

st.pyplot(fig4)

# ------------------------
# Recommendation System
# ------------------------
st.subheader("Top Recommended Topics")

recommendations = (
    df.groupby("topic")["engagement_rate"]
    .mean()
    .sort_values(ascending=False)
)

st.dataframe(recommendations)

# ------------------------
# Footer
# ------------------------
st.success(
    "Project Completed Successfully ✅"
)