import unittest
import pandas as pd

from iraq_gender_hate_tracker.statistics import (
    get_summary,
    get_daily_trends,
    get_category_distribution,
    get_platform_distribution
)


class TestStatistics(unittest.TestCase):

    def setUp(self):
        self.df = pd.DataFrame({
            "post_id": ["P001", "P002", "P003", "P004"],
            "date": pd.to_datetime([
                "2026-11-01",
                "2026-11-01",
                "2026-11-02",
                "2026-11-02"
            ]),
            "platform": [
                "TikTok", "Facebook",
                "TikTok", "YouTube"
            ],
            "is_flagged": [True, False, True, False],
            "category": [
                "Harassment",
                "Non-abusive",
                "Threats",
                "Non-abusive"
            ]
        })

    def test_summary(self):
        result = get_summary(self.df)

        self.assertEqual(result["total_posts"], 4)
        self.assertEqual(result["flagged_posts"], 2)
        self.assertEqual(result["flagged_rate"], 50.0)

    def test_daily_trends(self):
        result = get_daily_trends(self.df)

        self.assertEqual(len(result), 2)
        self.assertEqual(result["flagged_posts"].sum(), 2)
        self.assertEqual(result["total_posts"].sum(), 4)

    def test_category_distribution(self):
        result = get_category_distribution(self.df)

        self.assertEqual(result["count"].sum(), 2)
        self.assertNotIn(
            "Non-abusive",
            result["category"].tolist()
        )

    def test_platform_distribution(self):
        result = get_platform_distribution(self.df)

        self.assertEqual(result["count"].sum(), 4)
        self.assertEqual(len(result), 3)

    def test_empty_dataset(self):
        result = get_summary(self.df.iloc[0:0])

        self.assertEqual(result["total_posts"], 0)
        self.assertEqual(result["flagged_posts"], 0)
        self.assertEqual(result["flagged_rate"], 0)


if __name__ == "__main__":
    unittest.main()
