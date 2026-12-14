/*
Load order: import data/processed/social_media_posts_clean.csv into STG_SOCIAL_POSTS first.
In SQL Developer use Import Data and map columns by header, or use the SQL*Loader control file.
This script is designed to be re-runnable without duplicating dimension or fact rows.
*/

-- Date dimension
INSERT INTO dim_date (
    date_key, calendar_date, year_num, quarter_num, month_num, month_name,
    year_month, day_of_month, day_name, day_of_week_num, is_weekend
)
SELECT DISTINCT
    TO_NUMBER(TO_CHAR(TO_DATE(s.post_date, 'YYYY-MM-DD'), 'YYYYMMDD')),
    TO_DATE(s.post_date, 'YYYY-MM-DD'),
    EXTRACT(YEAR FROM TO_DATE(s.post_date, 'YYYY-MM-DD')),
    TO_NUMBER(TO_CHAR(TO_DATE(s.post_date, 'YYYY-MM-DD'), 'Q')),
    EXTRACT(MONTH FROM TO_DATE(s.post_date, 'YYYY-MM-DD')),
    TO_CHAR(TO_DATE(s.post_date, 'YYYY-MM-DD'), 'FMMonth', 'NLS_DATE_LANGUAGE=ENGLISH'),
    TO_CHAR(TO_DATE(s.post_date, 'YYYY-MM-DD'), 'YYYY-MM'),
    EXTRACT(DAY FROM TO_DATE(s.post_date, 'YYYY-MM-DD')),
    s.day_name,
    CASE s.day_name WHEN 'Monday' THEN 1 WHEN 'Tuesday' THEN 2 WHEN 'Wednesday' THEN 3
         WHEN 'Thursday' THEN 4 WHEN 'Friday' THEN 5 WHEN 'Saturday' THEN 6 ELSE 7 END,
    CASE WHEN s.day_name IN ('Saturday', 'Sunday') THEN 'Y' ELSE 'N' END
FROM stg_social_posts s
WHERE s.post_status = 'ACTIVE'
  AND NOT EXISTS (
      SELECT 1 FROM dim_date d
      WHERE d.date_key = TO_NUMBER(TO_CHAR(TO_DATE(s.post_date, 'YYYY-MM-DD'), 'YYYYMMDD'))
  );

INSERT INTO dim_platform (platform)
SELECT DISTINCT s.platform
FROM stg_social_posts s
WHERE s.post_status = 'ACTIVE'
  AND s.platform IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM dim_platform d WHERE d.platform = s.platform);

INSERT INTO dim_creator (creator_name)
SELECT DISTINCT s.creator_name
FROM stg_social_posts s
WHERE s.post_status = 'ACTIVE'
  AND s.creator_name IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM dim_creator d WHERE d.creator_name = s.creator_name);

INSERT INTO dim_content (content_type)
SELECT DISTINCT s.content_type
FROM stg_social_posts s
WHERE s.post_status = 'ACTIVE'
  AND s.content_type IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM dim_content d WHERE d.content_type = s.content_type);

INSERT INTO dim_category (category)
SELECT DISTINCT s.category
FROM stg_social_posts s
WHERE s.post_status = 'ACTIVE'
  AND s.category IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM dim_category d WHERE d.category = s.category);

-- Fact table: join each staged record to its dimension keys.
INSERT INTO fact_social_posts (
    post_id, date_key, platform_key, creator_key, content_key, category_key,
    post_datetime, post_hour, views, likes, comments, shares, saves,
    engagement_count, engagement_rate_pct, is_viral_outlier
)
SELECT
    s.post_id,
    TO_NUMBER(TO_CHAR(TO_DATE(s.post_date, 'YYYY-MM-DD'), 'YYYYMMDD')),
    p.platform_key,
    cr.creator_key,
    ct.content_key,
    ca.category_key,
    TO_TIMESTAMP(s.post_datetime, 'YYYY-MM-DD HH24:MI:SS'),
    s.post_hour,
    s.views, s.likes, s.comments, s.shares, s.saves,
    s.engagement_count, s.engagement_rate_pct,
    CASE WHEN s.is_viral_outlier = 'Y' THEN 'Y' ELSE 'N' END
FROM stg_social_posts s
JOIN dim_platform p ON p.platform = s.platform
JOIN dim_creator cr ON cr.creator_name = s.creator_name
JOIN dim_content ct ON ct.content_type = s.content_type
JOIN dim_category ca ON ca.category = s.category
WHERE s.post_status = 'ACTIVE'
  AND NOT EXISTS (SELECT 1 FROM fact_social_posts f WHERE f.post_id = s.post_id);

COMMIT;

-- Row-count reconciliation.
SELECT 'STAGING_ACTIVE' AS table_name, COUNT(*) AS row_count
FROM stg_social_posts WHERE post_status = 'ACTIVE'
UNION ALL
SELECT 'FACT_SOCIAL_POSTS', COUNT(*) FROM fact_social_posts;
