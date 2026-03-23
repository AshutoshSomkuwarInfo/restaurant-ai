import streamlit as st
import pandas as pd
import plotly.express as px
import os
from aspect import extract_aspects
from sentiment import predict_sentiment

st.set_page_config(layout="wide")

st.title("🍽 Restaurant Review Intelligence")

# ----------------------------
# LOAD DATA
# ----------------------------
@st.cache_data
def load_data():
    ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    
    file_path = os.path.join(ROOT_DIR, "reviews.csv")

    df = pd.read_csv(file_path)
    df = df[['Review', 'Rating']].dropna()
    
    return df

df = load_data()
st.write("Dataset Loaded:", df.shape)

# ----------------------------
# ANALYZE BUTTON
# ----------------------------
if st.button("Run Analysis on Dataset"):
    
    results = []

    for review in df['Review'][:500]:  # limit for speed
        aspects = extract_aspects(review)
        
        for aspect in aspects:
            sentiment = predict_sentiment(review)
            results.append({
                "aspect": aspect,
                "sentiment": sentiment
            })

    result_df = pd.DataFrame(results)
    st.success("Analysis Complete ✅")

    # ----------------------------
    # SUMMARY INSIGHTS
    # ----------------------------
    st.subheader("📊 Key Insights")

    total = len(result_df)

    positive = (result_df['sentiment'] == 'POSITIVE').sum()
    negative = (result_df['sentiment'] == 'NEGATIVE').sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Aspects", total)
    col2.metric("Positive", positive)
    col3.metric("Negative", negative)

    st.subheader("🚨 Top Problem Areas")
    neg_df = result_df[result_df['sentiment'] == 'NEGATIVE']

    if not neg_df.empty:
        top_problems = neg_df['aspect'].value_counts().head(3)
        st.bar_chart(top_problems)
    else:
        st.write("No major complaints")
   
   
    st.subheader("🌟 Best Performing Aspect")
    pos_df = result_df[result_df['sentiment'] == 'POSITIVE']

    if not pos_df.empty:
        best = pos_df['aspect'].value_counts().idxmax()
        st.success(f"{best} is performing best")

    # ----------------------------
    # CHART 1: SENTIMENT PIE
    # ----------------------------
    st.subheader("Sentiment Distribution")
    fig1 = px.pie(result_df, names="sentiment")
    st.plotly_chart(fig1)

    # ----------------------------
    # CHART 2: ASPECT COUNT
    # ----------------------------
    st.subheader("Aspect Frequency")
    fig2 = px.bar(result_df, x="aspect")
    st.plotly_chart(fig2)

    # ----------------------------
    # CHART 3: ASPECT vs SENTIMENT
    # ----------------------------
    st.subheader("Aspect Sentiment Breakdown")

    grouped = result_df.groupby(["aspect", "sentiment"]).size().reset_index(name="count")

    fig3 = px.bar(
        grouped,
        x="aspect",
        y="count",
        color="sentiment",
        barmode="group"
    )

    st.plotly_chart(fig3)

    # ----------------------------
    # TOP COMPLAINTS
    # ----------------------------
    st.subheader("🚨 Top Complaints")

    negative_df = result_df[result_df['sentiment'] == 'NEGATIVE']

    if not negative_df.empty:
        top_issues = negative_df['aspect'].value_counts()
        st.bar_chart(top_issues)
    else:
        st.write("No major complaints detected")