from pathlib import Path
import random
import pandas as pd

random.seed(42)

N_POSTS = 1000

platforms = [
    "TikTok",
    "Facebook",
    "Instagram",
    "X",
    "YouTube"
]

categories = [
    "Gender-based insults",
    "Defamation",
    "Harassment",
    "Threats",
    "Other abuse"
]

dates = pd.date_range(
    start="2026-11-01",
    periods=30
)

records = []

for i in range(N_POSTS):

    is_flagged = random.random() < 0.15

    records.append({
        "post_id": f"P{i + 1:05d}",
        "date": random.choice(dates).strftime("%Y-%m-%d"),
        "platform": random.choice(platforms),
        "is_flagged": is_flagged,
        "category": (
            random.choice(categories)
            if is_flagged
            else "Non-abusive"
        )
    })

df = pd.DataFrame(records)

output = Path("data/sample/posts.csv")
output.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output, index=False)

print(f"Generated {len(df)} synthetic records")
print(f"Saved to: {output}")
print(df.head())
