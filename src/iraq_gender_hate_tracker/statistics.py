import pandas as pd


def load_data(path):
    """Load the research dataset."""
    return pd.read_csv(path, parse_dates=["date"])


def get_summary(df):
    """Calculate overall monitoring metrics."""

    total = len(df)
    flagged = int(df["is_flagged"].sum())

    rate = (flagged / total * 100) if total else 0

    return {
        "total_posts": total,
        "flagged_posts": flagged,
        "flagged_rate": round(rate, 2)
    }


def get_daily_trends(df):
    """Calculate flagged content per day."""

    return (
        df.groupby("date")
        .agg(
            total_posts=("post_id", "count"),
            flagged_posts=("is_flagged", "sum")
        )
        .reset_index()
        .sort_values("date")
    )


def get_category_distribution(df):
    """Calculate the distribution of abuse categories."""

    flagged = df[df["is_flagged"]]

    return (
        flagged["category"]
        .value_counts()
        .rename_axis("category")
        .reset_index(name="count")
    )


def get_platform_distribution(df):
    """Calculate monitored content per platform."""

    return (
        df["platform"]
        .value_counts()
        .rename_axis("platform")
        .reset_index(name="count")
    )
