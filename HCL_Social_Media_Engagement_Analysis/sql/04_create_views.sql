CREATE OR REPLACE VIEW vw_post_kpis AS
SELECT
    f.post_id,
    d.calendar_date,
    d.day_name,
    f.post_hour,
    p.platform,
    ca.category,
    ct.content_type,
    cr.creator_name,
    f.views,
    f.likes,
    f.comments,
    f.shares,
    f.saves,
    f.engagement_count,
    f.engagement_rate_pct,
    f.is_viral_outlier
FROM fact_social_posts f
JOIN dim_date d ON d.date_key = f.date_key
JOIN dim_platform p ON p.platform_key = f.platform_key
JOIN dim_creator cr ON cr.creator_key = f.creator_key
JOIN dim_content ct ON ct.content_key = f.content_key
JOIN dim_category ca ON ca.category_key = f.category_key;

CREATE OR REPLACE VIEW vw_engagement_by_content AS
SELECT
    ct.content_type,
    COUNT(*) AS post_count,
    AVG(f.engagement_rate_pct) AS average_post_er_pct,
    SUM(f.engagement_count) / NULLIF(SUM(f.views), 0) * 100 AS weighted_er_pct
FROM fact_social_posts f
JOIN dim_content ct ON ct.content_key = f.content_key
WHERE f.engagement_rate_pct IS NOT NULL
GROUP BY ct.content_type;

CREATE OR REPLACE VIEW vw_posting_time_performance AS
SELECT
    d.day_name,
    f.post_hour,
    COUNT(*) AS post_count,
    AVG(f.engagement_rate_pct) AS average_post_er_pct
FROM fact_social_posts f
JOIN dim_date d ON d.date_key = f.date_key
WHERE f.engagement_rate_pct IS NOT NULL
GROUP BY d.day_name, f.post_hour;
