```python
"""
Bug demo: Empty review text sent to the AI for sentiment analysis.

Run: python bug_demo.py
Needs: pandas
"""

import pandas as pd


def reviews_before(df):
    """Original logic: all reviews are sent for AI analysis."""
    return df["review_text"].tolist(), []


def reviews_after(df):
    """Fixed logic: empty reviews are skipped."""
    data = df.copy()

    data["review_text"] = data["review_text"].fillna("").astype(str).str.strip()

    skipped = data[data["review_text"] == ""].index.tolist()

    valid_reviews = data[data["review_text"] != ""]

    return valid_reviews["review_text"].tolist(), skipped


if __name__ == "__main__":

    # Sample hotel review dataset
    df = pd.DataFrame({
        "review_id": [1, 2, 3, 4, 5],
        "hotel_branch": ["Chennai", "Bangalore", "Mumbai", "Chennai", "Delhi"],
        "rating": [5, 2, 4, 3, 1],
        "review_text": [
            "Excellent hotel and friendly staff",
            "Very poor room cleanliness",
            "Good food and comfortable stay",
            "   ",
            None
        ]
    })

    print("Total reviews:", len(df))

    print("\n=== BEFORE (buggy) ===")
    reviews, _ = reviews_before(df)

    print("Reviews sent to AI:", len(reviews))

    for review in reviews:
        print(repr(review))

    print("\n=== AFTER (fixed) ===")

    reviews, skipped = reviews_after(df)

    print("Valid reviews sent to AI:", len(reviews))
    print("Skipped empty reviews:", skipped)

    for review in reviews:
        print(repr(review))

    assert len(reviews) == 3
    assert len(skipped) == 2

    print("\nTest passed: Empty reviews are skipped.")
```
