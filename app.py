import streamlit as st
import pandas as pd
import plotly.express as px

def load_css():
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

from utils.youtube_api import get_video_comments, get_video_stats
from utils.sentiment import analyze_sentiment
from utils.helper import extract_video_id

st.set_page_config(page_title="YouTube Sentiment Analyzer", layout="wide")

st.title("YouTube Comment Sentiment Analysis Dashboard")

with st.sidebar:
    st.title("Dashboard")
    st.markdown("### YouTube Sentiment Analyzer")
    st.markdown("---")
    st.info("Analyze audience reaction using AI sentiment analysis.")


video_url = st.text_input("Enter YouTube Video URL")

if st.button("Analyze"):

    if video_url:

        video_id = extract_video_id(video_url)

        with st.spinner("Fetching Data..."):

            comments = get_video_comments(video_id)
            stats = get_video_stats(video_id)

        st.subheader(stats["title"])

        col1,col2,col3 = st.columns(3)
        col1.metric("Views", stats["views"])
        col2.metric("Likes", stats["likes"])
        col3.metric("Comments", stats["comments"])

        df = pd.DataFrame(comments, columns=["Comment"])

        df["Sentiment"] = df["Comment"].apply(analyze_sentiment)

        sentiment_counts = df["Sentiment"].value_counts().reset_index()
        sentiment_counts.columns=["Sentiment","Count"]

        st.subheader("Sentiment Distribution")

        colA,colB = st.columns(2)

        with colA:
            pie = px.pie(sentiment_counts, values="Count", names="Sentiment")
            st.plotly_chart(pie, use_container_width=True)

        with colB:
            bar = px.bar(sentiment_counts, x="Sentiment", y="Count")
            st.plotly_chart(bar, use_container_width=True)

        st.subheader("Comments Table")
        st.dataframe(df)

    else:
        st.warning("Please enter a video URL")
