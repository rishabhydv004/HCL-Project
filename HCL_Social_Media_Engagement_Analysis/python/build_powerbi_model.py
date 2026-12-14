"""Create star-schema CSV files for the Power BI semantic model."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INFILE = ROOT / "data" / "processed" / "social_media_posts_clean.csv"
OUTDIR = ROOT / "data" / "powerbi_model"
OUTDIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    df = pd.read_csv(INFILE, parse_dates=["post_datetime", "post_date"])
    df["post_date"] = pd.to_datetime(df["post_date"])

    dates = pd.DataFrame({"calendar_date": sorted(df["post_date"].dropna().unique())})
    dates["calendar_date"] = pd.to_datetime(dates["calendar_date"])
    dates["date_key"] = dates["calendar_date"].dt.strftime("%Y%m%d").astype(int)
    dates["year_num"] = dates["calendar_date"].dt.year
    dates["quarter_num"] = dates["calendar_date"].dt.quarter
    dates["month_num"] = dates["calendar_date"].dt.month
    dates["month_name"] = dates["calendar_date"].dt.month_name()
    dates["year_month"] = dates["calendar_date"].dt.strftime("%Y-%m")
    dates["day_of_month"] = dates["calendar_date"].dt.day
    dates["day_name"] = dates["calendar_date"].dt.day_name()
    dates["day_of_week_num"] = dates["calendar_date"].dt.dayofweek + 1
    dates["is_weekend"] = dates["day_of_week_num"].isin([6, 7]).map({True: "Y", False: "N"})

    def dimension(values, key_name: str, value_name: str) -> tuple[pd.DataFrame, dict]:
        unique_values = sorted(pd.Series(values).dropna().astype(str).unique())
        dim = pd.DataFrame({value_name: unique_values})
        dim.insert(0, key_name, range(1, len(dim) + 1))
        return dim, dict(zip(unique_values, dim[key_name]))

    dim_platform, platform_map = dimension(df["platform"], "platform_key", "platform")
    dim_creator, creator_map = dimension(df["creator_name"], "creator_key", "creator_name")
    dim_content, content_map = dimension(df["content_type"], "content_key", "content_type")
    dim_category, category_map = dimension(df["category"], "category_key", "category")

    fact = pd.DataFrame({
        "post_id": df["post_id"],
        "date_key": df["post_date"].dt.strftime("%Y%m%d").astype(int),
        "platform_key": df["platform"].map(platform_map),
        "creator_key": df["creator_name"].map(creator_map),
        "content_key": df["content_type"].map(content_map),
        "category_key": df["category"].map(category_map),
        "post_datetime": df["post_datetime"].dt.strftime("%Y-%m-%d %H:%M:%S"),
        "post_hour": df["post_hour"].astype(int),
        "views": df["views"].astype(int),
        "likes": df["likes"].astype(int),
        "comments": df["comments"].astype(int),
        "shares": df["shares"].astype(int),
        "saves": df["saves"].astype(int),
        "engagement_count": df["engagement_count"].astype(int),
        "engagement_rate_pct": df["engagement_rate_pct"],
        "is_viral_outlier": df["is_viral_outlier"],
    })

    dates.to_csv(OUTDIR / "DimDate.csv", index=False, date_format="%Y-%m-%d")
    dim_platform.to_csv(OUTDIR / "DimPlatform.csv", index=False)
    dim_creator.to_csv(OUTDIR / "DimCreator.csv", index=False)
    dim_content.to_csv(OUTDIR / "DimContent.csv", index=False)
    dim_category.to_csv(OUTDIR / "DimCategory.csv", index=False)
    fact.to_csv(OUTDIR / "FactSocialPosts.csv", index=False, float_format="%.6f")
    print(f"Power BI star-schema CSVs created in {OUTDIR}")


if __name__ == "__main__":
    main()
