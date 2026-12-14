"""Exploratory analysis, verification sample, charts and insight summary."""
from __future__ import annotations
from pathlib import Path
import json
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
INFILE = ROOT / "data" / "processed" / "social_media_posts_clean.csv"
OUT = ROOT / "outputs"
CHARTS = OUT / "charts"
DOCS = ROOT / "docs"
CHARTS.mkdir(parents=True, exist_ok=True)


def main() -> None:
    df = pd.read_csv(INFILE, parse_dates=["post_datetime", "post_date"])
    valid = df.loc[df["views"] > 0].copy()
    valid["recomputed_er"] = (
        valid["likes"] + valid["comments"] + valid["shares"] + valid["saves"]
    ) / valid["views"] * 100
    valid["er_difference"] = (valid["engagement_rate_pct"] - valid["recomputed_er"]).abs()

    # Verification file: independently recompute ER for the 10 highest-rate eligible posts.
    verification = valid.nlargest(10, "engagement_rate_pct")[
        ["post_id", "views", "likes", "comments", "shares", "saves", "engagement_rate_pct", "recomputed_er", "er_difference"]
    ].copy()
    verification.to_csv(OUT / "engagement_rate_verification_10_posts.csv", index=False, float_format="%.8f")
    assert len(verification) == 10
    assert (verification["er_difference"] < 1e-5).all(), "Engagement-rate verification failed"

    overall_avg_er = float(valid["engagement_rate_pct"].mean())
    total_engagements = int(valid["engagement_count"].sum())
    total_views = int(valid["views"].sum())
    weighted_er = total_engagements / total_views * 100 if total_views else np.nan

    content = valid.groupby("content_type", as_index=False).agg(
        posts=("post_id", "count"), average_er_pct=("engagement_rate_pct", "mean"),
        weighted_er_pct=("engagement_count", "sum"), total_views=("views", "sum"),
    )
    content["weighted_er_pct"] = content["weighted_er_pct"] / content["total_views"] * 100
    content = content.sort_values("average_er_pct", ascending=False)
    day = valid.groupby("day_name", as_index=False).agg(
        posts=("post_id", "count"), average_er_pct=("engagement_rate_pct", "mean")
    )
    day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    day["day_name"] = pd.Categorical(day["day_name"], categories=day_order, ordered=True)
    day = day.sort_values("day_name")
    hour = valid.groupby("post_hour", as_index=False).agg(
        posts=("post_id", "count"), average_er_pct=("engagement_rate_pct", "mean")
    ).sort_values("average_er_pct", ascending=False)
    category = valid.groupby("category", as_index=False).agg(
        posts=("post_id", "count"), average_er_pct=("engagement_rate_pct", "mean")
    ).sort_values("average_er_pct", ascending=False)
    platform = valid.groupby("platform", as_index=False).agg(
        posts=("post_id", "count"), average_er_pct=("engagement_rate_pct", "mean"),
        views=("views", "sum"), engagements=("engagement_count", "sum")
    ).sort_values("average_er_pct", ascending=False)

    # Pick winners from groups with adequate sample sizes to reduce small-group noise.
    eligible_days = day.loc[day["posts"] >= 50]
    best_day = eligible_days.sort_values("average_er_pct", ascending=False).iloc[0]
    eligible_hours = hour.loc[hour["posts"] >= 25]
    best_hour = eligible_hours.iloc[0]
    best_content = content.iloc[0]

    top10 = valid.nlargest(10, "engagement_rate_pct")[
        ["post_id", "platform", "category", "content_type", "post_datetime", "views", "likes", "comments", "shares", "saves", "engagement_rate_pct", "is_viral_outlier"]
    ]
    top10.to_csv(OUT / "top_10_posts.csv", index=False, float_format="%.4f")
    content.to_csv(OUT / "engagement_by_content_type.csv", index=False, float_format="%.4f")
    day.to_csv(OUT / "engagement_by_day.csv", index=False, float_format="%.4f")
    hour.to_csv(OUT / "engagement_by_hour.csv", index=False, float_format="%.4f")
    category.to_csv(OUT / "engagement_by_category.csv", index=False, float_format="%.4f")
    platform.to_csv(OUT / "engagement_by_platform.csv", index=False, float_format="%.4f")

    # 1. Content-type ranking.
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(content["content_type"], content["average_er_pct"])
    ax.set_title("Average Post Engagement Rate by Content Type")
    ax.set_xlabel("Content type")
    ax.set_ylabel("Average engagement rate (%)")
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout(); fig.savefig(CHARTS / "engagement_by_content_type.png", dpi=170); plt.close(fig)

    # 2. Day of week.
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(day["day_name"].astype(str), day["average_er_pct"])
    ax.set_title("Average Engagement Rate by Posting Day")
    ax.set_xlabel("Day")
    ax.set_ylabel("Average engagement rate (%)")
    ax.tick_params(axis="x", rotation=25)
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout(); fig.savefig(CHARTS / "engagement_by_day.png", dpi=170); plt.close(fig)

    # 3. Hour of day.
    hour_sorted = valid.groupby("post_hour")["engagement_rate_pct"].mean().sort_index()
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(hour_sorted.index, hour_sorted.values, marker="o")
    ax.set_title("Average Engagement Rate by Posting Hour")
    ax.set_xlabel("Hour of day (24-hour clock)")
    ax.set_ylabel("Average engagement rate (%)")
    ax.set_xticks(range(0, 24))
    ax.grid(alpha=0.25)
    fig.tight_layout(); fig.savefig(CHARTS / "engagement_by_hour.png", dpi=170); plt.close(fig)

    # 4. Day-hour heatmap.
    heat = valid.pivot_table(index="day_name", columns="post_hour", values="engagement_rate_pct", aggfunc="mean")
    heat = heat.reindex(day_order)
    fig, ax = plt.subplots(figsize=(12, 5.5))
    image = ax.imshow(heat, aspect="auto")
    ax.set_title("Average Engagement Rate Heatmap: Day vs Hour")
    ax.set_xlabel("Posting hour")
    ax.set_ylabel("Posting day")
    ax.set_xticks(range(len(heat.columns)), labels=list(heat.columns))
    ax.set_yticks(range(len(heat.index)), labels=list(heat.index))
    fig.colorbar(image, ax=ax, label="Average engagement rate (%)")
    fig.tight_layout(); fig.savefig(CHARTS / "day_hour_heatmap.png", dpi=170); plt.close(fig)

    # 5. Views distribution with viral outlier flag.
    fig, ax = plt.subplots(figsize=(9, 5))
    normal = df.loc[df["is_viral_outlier"] == "N", "views"]
    viral = df.loc[df["is_viral_outlier"] == "Y", "views"]
    ax.boxplot([normal[normal > 0], viral[viral > 0]], labels=["Non-flagged", "Viral outlier"])
    ax.set_yscale("log")
    ax.set_title("Views Distribution: Viral Outliers Retained (Log Scale)")
    ax.set_ylabel("Views (log scale)")
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout(); fig.savefig(CHARTS / "views_outlier_boxplot.png", dpi=170); plt.close(fig)

    summary = {
        "dataset_type": "Synthetic / fictional training data; not actual platform analytics",
        "clean_post_rows": int(len(df)),
        "posts_with_defined_engagement_rate": int(len(valid)),
        "total_views": total_views,
        "total_engagements": total_engagements,
        "average_post_engagement_rate_pct": round(overall_avg_er, 4),
        "weighted_engagement_rate_pct": round(weighted_er, 4),
        "viral_outlier_posts": int((df["is_viral_outlier"] == "Y").sum()),
        "zero_view_posts": int((df["views"] == 0).sum()),
        "best_posting_day": str(best_day["day_name"]),
        "best_posting_day_average_er_pct": round(float(best_day["average_er_pct"]), 4),
        "best_posting_day_sample_size": int(best_day["posts"]),
        "best_posting_hour_24h": int(best_hour["post_hour"]),
        "best_posting_hour_average_er_pct": round(float(best_hour["average_er_pct"]), 4),
        "best_posting_hour_sample_size": int(best_hour["posts"]),
        "top_content_type": str(best_content["content_type"]),
        "top_content_type_average_er_pct": round(float(best_content["average_er_pct"]), 4),
        "content_type_ranking": [
            {"content_type": str(r.content_type), "average_er_pct": round(float(r.average_er_pct), 4), "posts": int(r.posts)}
            for r in content.itertuples()
        ],
        "category_ranking": [
            {"category": str(r.category), "average_er_pct": round(float(r.average_er_pct), 4), "posts": int(r.posts)}
            for r in category.itertuples()
        ],
        "platform_ranking": [
            {"platform": str(r.platform), "average_er_pct": round(float(r.average_er_pct), 4), "posts": int(r.posts)}
            for r in platform.itertuples()
        ],
    }
    (OUT / "analysis_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    content_lines = [
        "# Insights Summary",
        "",
        "**Important:** Every figure below is computed from the synthetic training dataset included in this repository. It is not a claim about real YouTube or Instagram performance.",
        "",
        "## KPI snapshot",
        "",
        f"- Clean posts: **{len(df):,}**",
        f"- Posts with defined engagement rate: **{len(valid):,}**",
        f"- Total views: **{total_views:,}**",
        f"- Total engagements (likes + comments + shares + saves): **{total_engagements:,}**",
        f"- Average post-level engagement rate: **{overall_avg_er:.2f}%**",
        f"- Weighted engagement rate: **{weighted_er:.2f}%**",
        f"- Viral-outlier posts flagged and retained: **{int((df['is_viral_outlier'] == 'Y').sum()):,}**",
        f"- Zero-view posts retained with blank ER: **{int((df['views'] == 0).sum()):,}**",
        "",
        "## Findings",
        "",
        f"- Best posting day by average post-level ER (minimum 50 posts): **{best_day['day_name']}** at **{best_day['average_er_pct']:.2f}%** across {int(best_day['posts'])} posts.",
        f"- Best posting hour by average post-level ER (minimum 25 posts): **{int(best_hour['post_hour']):02d}:00** at **{best_hour['average_er_pct']:.2f}%** across {int(best_hour['posts'])} posts.",
        f"- Highest-ranked content type: **{best_content['content_type']}** at **{best_content['average_er_pct']:.2f}%** average post-level ER.",
        "",
        "## Content-type ranking",
        "",
        "| Rank | Content type | Posts | Average post ER | Weighted ER |",
        "|---:|---|---:|---:|---:|",
    ]
    for idx, r in enumerate(content.itertuples(), 1):
        content_lines.append(f"| {idx} | {r.content_type} | {int(r.posts)} | {r.average_er_pct:.2f}% | {r.weighted_er_pct:.2f}% |")
    content_lines += ["", "## Category comparison", "", "| Category | Posts | Average post ER |", "|---|---:|---:|"]
    for r in category.itertuples():
        content_lines.append(f"| {r.category} | {int(r.posts)} | {r.average_er_pct:.2f}% |")
    content_lines += [
        "",
        "## Interpretation and limitations",
        "",
        "1. Average post-level ER gives every eligible post equal weight; weighted ER divides total engagements by total views and is dominated more by high-view posts.",
        "2. Posting-day and posting-hour winners are descriptive patterns in generated data, not causal recommendations. Real campaigns should validate them using account-specific experiments.",
        "3. Viral posts remain in the dataset and are marked with `is_viral_outlier = Y` so analysts can compare results with and without them.",
        "4. Zero-view posts remain available for audit counts but are excluded from rate averages because their denominator is zero.",
        "5. The results are for demonstrating a reproducible analytics workflow, not for making real social-media scheduling decisions.",
    ]
    (DOCS / "Insights_Summary.md").write_text("\n".join(content_lines) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
