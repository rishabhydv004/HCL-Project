"""Generate a reproducible synthetic social-media dataset for the HCL training project.

All rows are fictional and are not scraped from YouTube, Instagram, or any real account.
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd

SEED = 20261211
N_BASE_POSTS = 1600
ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    rng = np.random.default_rng(SEED)
    start = pd.Timestamp("2025-01-01")
    end = pd.Timestamp("2025-12-31 23:59:59")
    seconds = int((end - start).total_seconds())

    day_names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    day_factor = {
        "Monday": 0.91, "Tuesday": 0.96, "Wednesday": 0.99,
        "Thursday": 1.03, "Friday": 1.10, "Saturday": 1.24, "Sunday": 1.16,
    }
    hour_factor = {
        7: 0.82, 8: 0.85, 9: 0.91, 10: 0.97, 11: 1.00, 12: 0.98,
        13: 0.94, 14: 0.96, 15: 0.99, 16: 1.03, 17: 1.09, 18: 1.18,
        19: 1.30, 20: 1.34, 21: 1.22, 22: 1.02, 23: 0.88,
    }

    platforms = np.array(["YouTube", "Instagram"])
    platform_probs = [0.56, 0.44]
    categories = np.array(["Sports", "Entertainment"])
    content_types = np.array(["Video", "Short", "Reel", "Image", "Carousel"])
    content_probs = [0.25, 0.24, 0.24, 0.14, 0.13]
    content_base_er = {"Video": 4.2, "Short": 6.3, "Reel": 6.9, "Image": 4.8, "Carousel": 7.4}
    sports_creators = [f"SportsCreator_{i:02d}" for i in range(1, 16)]
    entertainment_creators = [f"EntertainmentCreator_{i:02d}" for i in range(1, 16)]

    timestamps = [start + pd.Timedelta(seconds=int(x)) for x in rng.integers(0, seconds + 1, size=N_BASE_POSTS)]
    records = []
    for i, ts in enumerate(timestamps, start=1):
        platform = str(rng.choice(platforms, p=platform_probs))
        category = str(rng.choice(categories, p=[0.52, 0.48]))
        content_type = str(rng.choice(content_types, p=content_probs))
        creator = str(rng.choice(sports_creators if category == "Sports" else entertainment_creators))
        day_name = ts.day_name()
        hour = int(ts.hour)

        median_views = 12500
        if platform == "YouTube":
            median_views *= 1.12
        if content_type in ("Short", "Reel"):
            median_views *= 1.22
        if content_type == "Image":
            median_views *= 0.72
        views = int(max(80, rng.lognormal(mean=np.log(median_views), sigma=0.82)))

        base_er = content_base_er[content_type]
        if category == "Sports" and content_type in ("Short", "Video"):
            base_er += 0.25
        if category == "Entertainment" and content_type in ("Reel", "Carousel"):
            base_er += 0.2
        if platform == "Instagram" and content_type in ("Reel", "Carousel", "Image"):
            base_er += 0.25
        rate = base_er * day_factor[day_name] * hour_factor.get(hour, 0.95)
        rate += rng.normal(0, 0.72)
        rate = float(np.clip(rate, 0.8, 16.0))

        # A small number of deliberately viral posts create a realistic heavy-tailed view distribution.
        is_viral = rng.random() < 0.025
        if is_viral:
            views = int(views * rng.uniform(8, 22))
            rate = min(18.0, rate * rng.uniform(1.00, 1.12))

        total_engagement = max(0, int(round(views * rate / 100)))
        proportions = np.array([0.78, 0.085, 0.075, 0.06])
        counts = rng.multinomial(total_engagement, proportions)
        records.append({
            "post_id": f"POST{i:05d}",
            "platform": platform,
            "creator_name": creator,
            "category": category,
            "content_type": content_type,
            "post_datetime": ts.strftime("%Y-%m-%d %H:%M:%S"),
            "views": views,
            "likes": int(counts[0]),
            "comments": int(counts[1]),
            "shares": int(counts[2]),
            "saves": int(counts[3]),
            "status": "ACTIVE",
        })

    base = pd.DataFrame(records)
    raw = base.copy()

    # Intentional data-quality cases for cleaning and validation demonstrations.
    duplicate_rows = base.sample(12, random_state=SEED).copy()
    duplicate_rows["views"] = duplicate_rows["views"].astype(int) + 7
    raw = pd.concat([raw, duplicate_rows], ignore_index=True)

    deleted = base.sample(18, random_state=SEED + 1).copy()
    deleted["post_id"] = [f"DEL{i:04d}" for i in range(1, len(deleted) + 1)]
    deleted["status"] = "DELETED"
    raw = pd.concat([raw, deleted], ignore_index=True)

    # Zero-view active records: retained, but engagement rate is undefined (NULL/blank).
    zero_idx = base.sample(12, random_state=SEED + 2).index
    zero_view_rows = base.loc[zero_idx].copy()
    zero_view_rows["post_id"] = [f"ZERO{i:03d}" for i in range(1, len(zero_view_rows) + 1)]
    zero_view_rows["views"] = 0
    zero_view_rows[["likes", "comments", "shares", "saves"]] = 0
    raw = pd.concat([raw, zero_view_rows], ignore_index=True)

    # Rows with incomplete required engagement metrics.
    missing_rows = base.sample(6, random_state=SEED + 3).copy()
    missing_rows["post_id"] = [f"MISS{i:03d}" for i in range(1, len(missing_rows) + 1)]
    missing_rows.loc[missing_rows.index[:3], "likes"] = np.nan
    missing_rows.loc[missing_rows.index[3:], "views"] = np.nan
    raw = pd.concat([raw, missing_rows], ignore_index=True)

    negative_rows = base.sample(3, random_state=SEED + 4).copy()
    negative_rows["post_id"] = [f"NEG{i:03d}" for i in range(1, len(negative_rows) + 1)]
    negative_rows["comments"] = -1
    raw = pd.concat([raw, negative_rows], ignore_index=True)

    invalid_date_rows = base.sample(3, random_state=SEED + 5).copy()
    invalid_date_rows["post_id"] = [f"DATE{i:03d}" for i in range(1, len(invalid_date_rows) + 1)]
    invalid_date_rows["post_datetime"] = "not-a-date"
    raw = pd.concat([raw, invalid_date_rows], ignore_index=True)

    missing_dimension_rows = base.sample(3, random_state=SEED + 6).copy()
    missing_dimension_rows["post_id"] = [f"DIM{i:03d}" for i in range(1, len(missing_dimension_rows) + 1)]
    missing_dimension_rows.loc[missing_dimension_rows.index[0], "category"] = np.nan
    missing_dimension_rows.loc[missing_dimension_rows.index[1], "platform"] = " "
    missing_dimension_rows.loc[missing_dimension_rows.index[2], "content_type"] = np.nan
    raw = pd.concat([raw, missing_dimension_rows], ignore_index=True)

    raw = raw.sample(frac=1, random_state=SEED).reset_index(drop=True)
    out = RAW_DIR / "social_media_posts_raw.csv"
    raw.to_csv(out, index=False)
    print(f"Generated {len(raw):,} raw rows at {out}")
    print("Dataset classification: SYNTHETIC / FICTIONAL TRAINING DATA")


if __name__ == "__main__":
    main()
