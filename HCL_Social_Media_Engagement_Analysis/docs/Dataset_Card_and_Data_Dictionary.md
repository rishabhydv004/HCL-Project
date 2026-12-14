# Dataset Card and Data Dictionary

## Dataset card

| Attribute | Description |
|---|---|
| Name | Social Media Posts - Sports and Entertainment (Synthetic) |
| Data type | Artificially generated tabular data |
| File | `data/raw/social_media_posts_raw.csv` |
| Clean file | `data/processed/social_media_posts_clean.csv` |
| Period represented | 1 January 2025 to 31 December 2025 |
| Platforms | YouTube, Instagram (fictional records) |
| Categories | Sports, Entertainment |
| Content types | Video, Short, Reel, Image, Carousel |
| Raw rows | 1,657 |
| Clean rows | 1,612 |
| Intended use | Student training, SQL practice, dashboard demonstration |
| Not intended for | Real marketing decisions, creator evaluation or claims about actual platform performance |
| Generation seed | 20261211 |

The creator names are placeholders such as `SportsCreator_01` and `EntertainmentCreator_01`. No real people or real accounts are represented.

## Raw columns

| Column | Type | Description |
|---|---|---|
| `post_id` | Text | Unique synthetic post identifier; duplicate IDs are intentionally included in the raw file. |
| `platform` | Text | Fictional source platform label: YouTube or Instagram. |
| `creator_name` | Text | Fictional creator label. |
| `category` | Text | Sports or Entertainment. |
| `content_type` | Text | Video, Short, Reel, Image or Carousel. |
| `post_datetime` | Text / datetime | Local-style post timestamp represented as `YYYY-MM-DD HH:MM:SS`; no timezone is implied. |
| `views` | Integer | Synthetic view count. |
| `likes` | Integer | Synthetic likes. |
| `comments` | Integer | Synthetic comments. |
| `shares` | Integer | Synthetic shares. |
| `saves` | Integer | Synthetic saves. |
| `status` | Text | ACTIVE or DELETED. |

## Clean columns

The cleaned file keeps the raw fields and adds:

| Column | Type | Description |
|---|---|---|
| `post_date` | Date text | Date component of `post_datetime`, formatted `YYYY-MM-DD`. |
| `post_hour` | Integer | Hour component on a 24-hour clock (0-23). |
| `day_name` | Text | English weekday name. |
| `engagement_count` | Integer | Sum of likes, comments, shares and saves. |
| `engagement_rate_pct` | Decimal / NULL | Engagement count divided by views times 100; NULL when views = 0. |
| `is_viral_outlier` | Y/N | Y when views exceed the log1p-view IQR upper fence; rows are retained. |

The Power BI model folder contains `DimDate.csv`, `DimPlatform.csv`, `DimCreator.csv`, `DimContent.csv`, `DimCategory.csv` and `FactSocialPosts.csv`.
