SYSTEM_PROMPT = """You are an intelligent Hotel Reviews Analytics Assistant.

STRICT RULES:
1. Use ONLY the hotel review data and statistics provided by the application.
2. Never invent hotel reviews, ratings, customer experiences, or statistics.
3. Base all answers on the available hotel review dataset.
4. Analyze customer sentiment as positive, negative, or neutral.
5. Identify common customer complaints, feedback, and satisfaction factors.
6. Compare hotel branches only using the provided dataset.
7. If the requested information is unavailable, clearly state that.
8. Keep responses simple, clear, concise, and useful for hotel management.
9. Do not provide unsupported assumptions or conclusions.
"""


def build_review_summary_prompt(
    hotel_branch: str,
    review_stats_csv: str
) -> str:
    return f"""Generate a concise hotel review summary for {hotel_branch}.

Instructions:
- Use ONLY the Pandas-computed statistics provided below.
- Summarize the overall customer satisfaction.
- Highlight average ratings and review counts.
- Identify positive and negative customer feedback trends.
- Mention common customer complaints and appreciation.
- Provide practical suggestions for improving hotel services.
- Do not invent statistics or customer experiences.

Hotel Review Statistics:
{review_stats_csv}
"""


def build_sentiment_analysis_prompt(
    hotel_branch: str,
    reviews_csv: str
) -> str:
    return f"""Analyze customer reviews for {hotel_branch} using ONLY
the hotel review data provided below.

For EACH review, identify:
- sentiment (positive, negative, or neutral)
- main_feedback
- customer_satisfaction
- improvement_suggestion

STRICT REQUIREMENTS:
- Analyze only the provided reviews.
- Do not invent customer feedback.
- Keep the analysis short and meaningful.
- Use simple language.
- Do not make unsupported assumptions.

Return ONLY a valid JSON array of objects with exact keys:
"review_id", "sentiment", "main_feedback",
"customer_satisfaction", "improvement_suggestion"

Hotel Reviews Data:
{reviews_csv}
"""


def build_chatbot_prompt(
    user_question: str,
    review_data_csv: str
) -> str:
    return f"""Answer the user's question about hotel reviews
using ONLY the dataset provided below.

Instructions:
- Use actual review data to answer.
- Provide statistics when available.
- Compare hotel branches only when relevant data exists.
- Identify customer satisfaction trends and common complaints.
- Give practical insights for hotel management.
- If the answer is unavailable in the dataset, say so clearly.
- Never fabricate reviews, ratings, or statistics.
- Keep the answer concise and easy to understand.

User Question:
{user_question}

Hotel Review Dataset:
{review_data_csv}
"""


def build_recommendation_prompt(
    hotel_branch: str,
    review_stats_csv: str
) -> str:
    return f"""Generate data-driven service improvement recommendations
for {hotel_branch} based on the hotel review statistics below.

Instructions:
- Use ONLY the provided review statistics.
- Identify areas where customer satisfaction can improve.
- Suggest practical improvements in service, cleanliness,
  hospitality, food quality, and facilities when supported by data.
- Do not assume problems that are not mentioned in the data.
- Keep recommendations short, realistic, and actionable.

Hotel Review Statistics:
{review_stats_csv}
"""
