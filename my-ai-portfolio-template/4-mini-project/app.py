
import os
import json
from pathlib import Path

import streamlit as st
import pandas as pd

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

CSV_PATH = Path(__file__).resolve().parent / "hotel_reviews.csv"

REQUIRED_COLUMNS = {
    "review_id",
    "hotel_branch",
    "stay_month",
    "rating",
    "review_text",
}


def get_groq_api_key():
    try:
        key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        key = ""

    return key or os.getenv("GROQ_API_KEY", "")


st.set_page_config(
    page_title="Hotel Reviews Chatbot",
    page_icon="🏨",
    layout="wide",
)

st.title("🏨 Hotel Reviews Analytics Chatbot")

st.markdown(
    "Ask questions about hotel ratings, branches, customer feedback, and review trends."
)


@st.cache_data
def load_reviews():
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"Could not find {CSV_PATH}")

    df = pd.read_csv(CSV_PATH)

    missing = REQUIRED_COLUMNS.difference(df.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {', '.join(sorted(missing))}"
        )

    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
    df = df.dropna(subset=["rating"])

    return df


@st.cache_data
def calculate_statistics(df):
    branch_stats = (
        df.groupby("hotel_branch", as_index=False)
        .agg(
            total_reviews=("review_id", "count"),
            average_rating=("rating", "mean"),
        )
        .sort_values(
            ["average_rating", "hotel_branch"],
            ascending=[False, True],
        )
    )

    month_stats = (
        df.groupby("stay_month", as_index=False)
        .agg(
            total_reviews=("review_id", "count"),
            average_rating=("rating", "mean"),
        )
        .sort_values("stay_month")
    )

    rating_counts = df["rating"].value_counts().sort_index()

    return {
        "total_reviews": int(len(df)),
        "average_rating": round(float(df["rating"].mean()), 2),
        "median_rating": round(float(df["rating"].median()), 2),
        "minimum_rating": float(df["rating"].min()),
        "maximum_rating": float(df["rating"].max()),
        "rating_distribution": {
            str(rating): int(count)
            for rating, count in rating_counts.items()
        },
        "branch_statistics": branch_stats.round(
            {"average_rating": 2}
        ).to_dict("records"),
        "month_statistics": month_stats.round(
            {"average_rating": 2}
        ).to_dict("records"),
    }


try:
    df = load_reviews()
    stats = calculate_statistics(df)

except (
    FileNotFoundError,
    ValueError,
    pd.errors.ParserError,
) as exc:
    st.error(str(exc))
    st.stop()


with st.sidebar:
    st.header("📊 Dataset Overview")

    st.metric("Total Reviews", stats["total_reviews"])
    st.metric("Average Rating", stats["average_rating"])
    st.metric("Median Rating", stats["median_rating"])

    st.caption(f"Dataset: {CSV_PATH.name}")

    st.divider()

    st.subheader("💡 Suggested Questions")

    st.markdown(
        """
        - What is the overall rating?
        - Which branch is best?
        - Which branch is worst?
        - Show rating distribution.
        - Compare ratings by branch.
        - Which month has the most reviews?
        - What are common customer complaints?
        - Summarize customer feedback.
        """
    )


st.subheader("📋 Hotel Review Data")

st.dataframe(df, use_container_width=True)

st.divider()

st.subheader("📈 Hotel Review Analytics")

col1, col2 = st.columns(2)

with col1:
    st.write("### Branch Average Ratings")

    branch_chart = pd.DataFrame(stats["branch_statistics"])

    if not branch_chart.empty:
        st.bar_chart(
            branch_chart.set_index("hotel_branch")["average_rating"]
        )

with col2:
    st.write("### Rating Distribution")

    rating_chart = pd.DataFrame(
        list(stats["rating_distribution"].items()),
        columns=["Rating", "Count"],
    )

    if not rating_chart.empty:
        st.bar_chart(
            rating_chart.set_index("Rating")["Count"]
        )


st.divider()


def local_answer(question):
    q = question.lower()

    branches = stats["branch_statistics"]
    months = stats["month_statistics"]

    if "best" in q or "highest" in q or "top branch" in q:
        best = branches[0]

        return (
            f"**{best['hotel_branch']}** has the highest average rating: "
            f"**{best['average_rating']} / 5** across "
            f"{best['total_reviews']} reviews."
        )

    if "worst" in q or "lowest" in q:
        worst = branches[-1]

        return (
            f"**{worst['hotel_branch']}** has the lowest average rating: "
            f"**{worst['average_rating']} / 5** across "
            f"{worst['total_reviews']} reviews."
        )

    if "distribution" in q or ("count" in q and "rating" in q):
        distribution = ", ".join(
            f"{rating} star: {count}"
            for rating, count in stats["rating_distribution"].items()
        )

        return f"Rating distribution: {distribution}."

    if "month" in q or "stay" in q:
        if not months:
            return "No monthly review data available."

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

        return "### Branch Performance\n\n" + "\n".join(lines)

    if "average" in q or "overall" in q or "rating" in q:
        return (
            f"The dataset contains **{stats['total_reviews']} reviews**.\n\n"
            f"The overall average rating is **{stats['average_rating']} / 5**.\n\n"
            f"The median rating is **{stats['median_rating']}**."
        )

    return None


def groq_answer(question):
    api_key = get_groq_api_key()

    if not api_key:
        return (
            "Groq API key is not configured. "
            "Add GROQ_API_KEY to your .env file or Streamlit Cloud Secrets."
        )

    try:
        client = Groq(api_key=api_key)

        review_context = df[
            ["hotel_branch", "stay_month", "rating", "review_text"]
        ].head(100).to_dict("records")

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a Hotel Reviews Analytics Chatbot. "
                        "Answer questions using the provided hotel statistics "
                        "and customer review records. "
                        "Do not invent review data, ratings, or hotel information. "
                        "If the provided data does not contain the answer, "
                        "clearly say that the information is not available. "
                        "Provide concise, clear answers with useful insights."
                    ),
                },
                {
                    "role": "user",
                    "content": (
                        f"Hotel Statistics:\n"
                        f"{json.dumps(stats, indent=2)}\n\n"
                        f"Customer Review Context:\n"
                        f"{json.dumps(review_context, indent=2)}\n\n"
                        f"Question:\n{question}"
                    ),
                },
            ],
            temperature=0.2,
        )

        return (
            response.choices[0].message.content
            or "No response received from Groq."
        )

    except Exception as exc:
        return f"I could not complete the AI analysis.\n\nError: {str(exc)}"


st.subheader("💬 Chat with Hotel Review Data")

if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


question = st.chat_input(
    "Ask about ratings, branches, reviews, or trends..."
)

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Analyzing hotel reviews..."):
            answer = local_answer(question)

            if answer is None:
                answer = groq_answer(question)

            st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
