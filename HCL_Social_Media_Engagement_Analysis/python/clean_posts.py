"""Clean raw synthetic social-media posts and create an auditable quality report."""
from __future__ import annotations

import json
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "social_media_posts_raw.csv"
PROCESSED_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "outputs"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

REQUIRED_TEXT = ["post_id", "platform", "creator_name", "category", "content_type", "status", "post_datetime"]
METRIC_COLUMNS = ["views", "likes", "comments", "shares", "saves"]


def clean_posts(input_file: Path = RAW_FILE) -> tuple[pd.DataFrame, dict]:
    df = pd.read_csv(input_file)
    rows_read = int(len(df))
    df.columns = [c.strip().lower() for c in df.columns]

    for col in ["platform", "creator_name", "category", "content_type", "status", "post_id"]:
        df[col] = df[col].astype("string").str.strip()

    duplicate_mask = df["post_id"].duplicated(keep="first")
    duplicate_count = int(duplicate_mask.sum())
    df = df.loc[~duplicate_mask].copy()

    status = df["status"].str.upper()
    deleted_mask = status.ne("ACTIVE") | status.isna()
    deleted_count = int(deleted_mask.sum())
    df = df.loc[~deleted_mask].copy()
    df["status"] = "ACTIVE"

    parsed_dt = pd.to_datetime(df["post_datetime"], errors="coerce")
    invalid_datetime_mask = parsed_dt.isna()
    invalid_datetime_count = int(invalid_datetime_mask.sum())
    df = df.loc[~invalid_datetime_mask].copy()
    parsed_dt = parsed_dt.loc[~invalid_datetime_mask]
    df["post_datetime"] = parsed_dt

    missing_required_mask = pd.Series(False, index=df.index)
    for col in ["platform", "creator_name", "category", "content_type"]:
        missing_required_mask |= df[col].isna() | df[col].eq("")
    missing_required_count = int(missing_required_mask.sum())
    df = df.loc[~missing_required_mask].copy()

    for col in METRIC_COLUMNS:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    missing_metric_mask = df[METRIC_COLUMNS].isna().any(axis=1)
    missing_metric_count = int(missing_metric_mask.sum())
    df = df.loc[~missing_metric_mask].copy()

    negative_metric_mask = (df[METRIC_COLUMNS] < 0).any(axis=1)
    negative_metric_count = int(negative_metric_mask.sum())
    df = df.loc[~negative_metric_mask].copy()

    for col in METRIC_COLUMNS:
        df[col] = df[col].astype("int64")

    # Zero-view rows remain in the cleaned dataset; their rate is undefined, not 0%.
    df["engagement_count"] = df[["likes", "comments", "shares", "saves"]].sum(axis=1)
    df["engagement_rate_pct"] = np.where(
        df["views"] > 0,
        df["engagement_count"] / df["views"] * 100.0,
        np.nan,
    )
    df["post_date"] = df["post_datetime"].dt.strftime("%Y-%m-%d")
    df["post_hour"] = df["post_datetime"].dt.hour.astype("int64")
    df["day_name"] = df["post_datetime"].dt.day_name()

    positive_views = df.loc[df["views"] > 0, "views"]
    log_views = np.log1p(positive_views)
    q1 = float(log_views.quantile(0.25))
    q3 = float(log_views.quantile(0.75))
    iqr = q3 - q1
    upper_log_fence = q3 + 1.5 * iqr
    upper_view_fence = float(np.expm1(upper_log_fence))
    df["is_viral_outlier"] = np.where(
        (df["views"] > 0) & (np.log1p(df["views"]) > upper_log_fence), "Y", "N"
    )

    df = df.sort_values("post_datetime").reset_index(drop=True)
    df["post_datetime"] = df["post_datetime"].dt.strftime("%Y-%m-%d %H:%M:%S")
    ordered = [
        "post_id", "platform", "creator_name", "category", "content_type",
        "post_datetime", "post_date", "post_hour", "day_name", "views", "likes",
        "comments", "shares", "saves", "engagement_count", "engagement_rate_pct",
        "is_viral_outlier", "status",
    ]
    df = df[ordered]

    quality = {
        "dataset_type": "Synthetic / fictional training dataset",
        "rows_read": rows_read,
        "duplicate_post_ids_removed": duplicate_count,
        "deleted_or_non_active_rows_excluded": deleted_count,
        "invalid_datetime_rows_removed": invalid_datetime_count,
        "missing_required_dimension_rows_removed": missing_required_count,
        "missing_metric_rows_removed": missing_metric_count,
        "negative_metric_rows_removed": negative_metric_count,
        "clean_rows_written": int(len(df)),
        "zero_view_rows_retained": int((df["views"] == 0).sum()),
        "rows_with_defined_engagement_rate": int(df["engagement_rate_pct"].notna().sum()),
        "viral_outliers_flagged_and_retained": int((df["is_viral_outlier"] == "Y").sum()),
        "viral_outlier_upper_view_fence_iqr_log_scale": round(upper_view_fence, 2),
        "outlier_method": "1.5 x IQR upper fence applied to log1p(views); records flagged, not removed",
        "engagement_rate_formula": "(likes + comments + shares + saves) / views * 100",
        "zero_view_policy": "Retain row; engagement_rate_pct is blank/NULL because division by zero is undefined.",
    }
    return df, quality


def main() -> None:
    cleaned, quality = clean_posts()
    out_csv = PROCESSED_DIR / "social_media_posts_clean.csv"
    cleaned.to_csv(out_csv, index=False, float_format="%.6f")
    (OUTPUT_DIR / "data_quality_report.json").write_text(json.dumps(quality, indent=2), encoding="utf-8")

    lines = [
        "# Data Quality Report",
        "",
        "**Dataset:** Synthetic / fictional sports and entertainment social-media posts.",
        "",
        "## Processing summary",
        "",
    ]
    for key, value in quality.items():
        lines.append(f"- **{key.replace('_', ' ').title()}:** {value}")
    lines += [
        "",
        "## Cleaning decisions",
        "",
        "1. Duplicate `post_id` values: keep the first occurrence and remove later copies.",
        "2. Deleted or non-active records: exclude from active-post performance analysis.",
        "3. Invalid timestamps, missing required dimensions, missing metric values, and negative metrics: exclude and count in this report.",
        "4. Zero-view records: retain for auditability; calculate the engagement rate as blank/NULL.",
        "5. Viral outliers: flag using the upper 1.5 x IQR fence on log-transformed views; do not delete them.",
        "6. Engagement rate: calculate from likes, comments, shares and saves divided by views, multiplied by 100.",
        "",
        "## Limitations",
        "",
        "The dataset is artificially generated for training. The quality counts demonstrate the cleaning pipeline and must not be described as platform-reported facts.",
    ]
    (ROOT / "docs" / "Data_Quality_Report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Cleaned {len(cleaned):,} rows -> {out_csv}")
    print(json.dumps(quality, indent=2))


if __name__ == "__main__":
    main()
