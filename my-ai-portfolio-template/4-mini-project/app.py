import os
import json
from pathlib import Path

import streamlit as st
import pandas as pd

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

CSV_PATH = Path(__file__).resolve().parent / "hotel_reviews.csv"
REQUIRED_COLUMNS = {"review_id", "hotel_branch", "stay_month", "rating", "review_text"}

st.set_page_config(page_title="Hotel Reviews Chatbot", page_icon="🏨", layout="wide")
st.title("🏨 Hotel Reviews Analytics Chatbot")


@st.cache_data
def load_reviews():
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"Could not find {CSV_PATH}")
    df = pd.read_csv(CSV_PATH)
    missing = REQUIRED_COLUMNS.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")
    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
    df = df.dropna(subset=["rating"])
    return df


@st.cache_data
def calculate_statistics(df):
    branch_stats = (
        df.groupby("hotel_branch", as_index=False)
        .agg(total_reviews=("review_id", "count"), average_rating=("rating", "mean"))
        .sort_values(["average_rating", "hotel_branch"], ascending=[False, True])
    )
    month_stats = (
        df.groupby("stay_month", as_index=False)
        .agg(total_reviews=("review_id", "count"), average_rating=("rating", "mean"))
        .sort_values("stay_month")
    )
    rating_counts = df["rating"].value_counts().sort_index()

    return {
        "total_reviews": int(len(df)),
        "average_rating": round(float(df["rating"].mean()), 2),
        "median_rating": round(float(df["rating"].median()), 2),
        "minimum_rating": int(df["rating"].min()),
        "maximum_rating": int(df["rating"].max()),
        "rating_distribution": {
            str(int(rating)): int(count) for rating, count in rating_counts.items()
        },
        "branch_statistics": branch_stats.round({"average_rating": 2}).to_dict("records"),
        "month_statistics": month_stats.round({"average_rating": 2}).to_dict("records"),
    }


try:
    df = load_reviews()
    stats = calculate_statistics(df)
except (FileNotFoundError, ValueError, pd.errors.ParserError) as exc:
    st.error(str(exc))
    st.stop()

with st.sidebar:
    st.subheader("Dataset")
    st.metric("Total reviews", stats["total_reviews"])
    st.metric("Average rating", stats["average_rating"])
    st.caption(f"Source: {CSV_PATH.name}")
    st.divider()
    st.subheader("Suggested questions")
    st.markdown(
        "- What is the overall rating?\n"
        "- Which branch is best?\n"
        "- Show rating distribution\n"
        "- Compare ratings by branch\n"
        "- Which month has the most reviews?"
    )

st.subheader("Hotel Review Data")
st.dataframe(df, use_container_width=True)

st.divider()
st.subheader("Chat with the hotel data")


def local_answer(question):
    q = question.lower()
    branches = stats["branch_statistics"]
    months = stats["month_statistics"]

    if "best" in q or "highest" in q or "top" in q:
        best = branches[0]
        return (
            f"**{best['hotel_branch']}** has the highest average rating: "
            f"**{best['average_rating']} / 5** across {best['total_reviews']} reviews."
        )

    if "worst" in q or "lowest" in q:
        worst = branches[-1]
        return (
            f"**{worst['hotel_branch']}** has the lowest average rating: "
            f"**{worst['average_rating']} / 5** across {worst['total_reviews']} reviews."
        )

    if "distribution" in q or "count" in q and "rating" in q:
        distribution = ", ".join(
            f"{rating} star: {count}"
            for rating, count in stats["rating_distribution"].items()
        )
        return f"Rating distribution: {distribution}."

    if "month" in q or "stay" in q:
        busiest = max(months, key=lambda item: item["total_reviews"])
        return (
            f"The month with the most reviews is **{busiest['stay_month']}** "
            f"with **{busiest['total_reviews']} reviews** "
            f"(average rating: {busiest['average_rating']} / 5)."
        )

    if "branch" in q or "hotel" in q:
        lines = [
            f"- **{item['hotel_branch']}**: {item['average_rating']} / 5 "
            f"({item['total_reviews']} reviews)"
            for item in branches
        ]
        return "Branch performance:\n" + "\n".join(lines)

    if "average" in q or "overall" in q or "rating" in q:
        return (
            f"The dataset contains **{stats['total_reviews']} reviews**. "
            f"The overall average rating is **{stats['average_rating']} / 5**, "
            f"with a median of **{stats['median_rating']}**."
        )

    return None


if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask about ratings, branches, months, or review trends...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Analyzing hotel reviews..."):
            answer = local_answer(question)

            if answer is None:
                api_key = os.environ.get("GROQ_API_KEY")
                if not api_key:
                    answer = (
                        "I can answer statistics about ratings, branches, and months. "
                        "For broader review-text analysis, configure GROQ_API_KEY."
                    )
                else:
                    try:
                        client = Groq(api_key=api_key)
                        response = client.chat.completions.create(
                            model="openai/gpt-oss-120b",
                            messages=[
                                {
                                    "role": "system",
                                    "content": (
                                        "You are a hotel reviews analytics chatbot. "
                                        "Answer only from the provided CSV statistics and "
                                        "review context. Be concise and do not invent data."
                                    ),
                                },
                                {
                                    "role": "user",
                                    "content": (
                                        f"Statistics: {json.dumps(stats, indent=2)}\n\n"
                                        f"Question: {question}"
                                    ),
                                },
                            ],
                            temperature=0.2,
                        )
                        answer = response.choices[0].message.content
                    except Exception as exc:
                        answer = f"I could not complete the AI analysis: {exc}"

            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})