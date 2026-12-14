/* Core analysis queries for project evaluation. */

-- 1. KPI snapshot: average post ER and weighted ER are intentionally separate.
SELECT
    COUNT(*) AS total_posts,
    SUM(views) AS total_views,
    SUM(likes) AS total_likes,
    SUM(comments) AS total_comments,
    SUM(shares) AS total_shares,
    SUM(saves) AS total_saves,
    SUM(engagement_count) AS total_engagements,
    ROUND(AVG(engagement_rate_pct), 4) AS average_post_er_pct,
    ROUND(SUM(engagement_count) / NULLIF(SUM(views), 0) * 100, 4) AS weighted_er_pct
FROM fact_social_posts;

-- 2. Top 10 posts by post-level engagement rate (zero-view posts naturally excluded).
SELECT post_id, views, likes, comments, shares, saves, engagement_rate_pct, is_viral_outlier
FROM fact_social_posts
WHERE engagement_rate_pct IS NOT NULL
ORDER BY engagement_rate_pct DESC
FETCH FIRST 10 ROWS ONLY;

-- 3. Rank content types by average post ER; include sample size.
SELECT c.content_type, COUNT(*) AS posts,
       ROUND(AVG(f.engagement_rate_pct), 4) AS average_post_er_pct,
       ROUND(SUM(f.engagement_count) / NULLIF(SUM(f.views), 0) * 100, 4) AS weighted_er_pct
FROM fact_social_posts f
JOIN dim_content c ON c.content_key = f.content_key
WHERE f.engagement_rate_pct IS NOT NULL
GROUP BY c.content_type
ORDER BY average_post_er_pct DESC;

-- 4. Best posting day by average post-level ER.
SELECT d.day_name, COUNT(*) AS posts,
       ROUND(AVG(f.engagement_rate_pct), 4) AS average_post_er_pct
FROM fact_social_posts f
JOIN dim_date d ON d.date_key = f.date_key
WHERE f.engagement_rate_pct IS NOT NULL
GROUP BY d.day_name
HAVING COUNT(*) >= 50
ORDER BY average_post_er_pct DESC;

-- 5. Best posting hour; minimum group size protects against tiny samples.
SELECT f.post_hour, COUNT(*) AS posts,
       ROUND(AVG(f.engagement_rate_pct), 4) AS average_post_er_pct
FROM fact_social_posts f
WHERE f.engagement_rate_pct IS NOT NULL
GROUP BY f.post_hour
HAVING COUNT(*) >= 25
ORDER BY average_post_er_pct DESC;

-- 6. Day-hour matrix dataset for a Power BI heatmap.
SELECT d.day_name, f.post_hour, COUNT(*) AS posts,
       ROUND(AVG(f.engagement_rate_pct), 4) AS average_post_er_pct
FROM fact_social_posts f
JOIN dim_date d ON d.date_key = f.date_key
WHERE f.engagement_rate_pct IS NOT NULL
GROUP BY d.day_name, f.post_hour
ORDER BY CASE d.day_name
    WHEN 'Monday' THEN 1 WHEN 'Tuesday' THEN 2 WHEN 'Wednesday' THEN 3
    WHEN 'Thursday' THEN 4 WHEN 'Friday' THEN 5 WHEN 'Saturday' THEN 6 ELSE 7 END,
    f.post_hour;

-- 7. Sports vs Entertainment.
SELECT ca.category, COUNT(*) AS posts,
       ROUND(AVG(f.engagement_rate_pct), 4) AS average_post_er_pct,
       SUM(f.views) AS total_views,
       SUM(f.engagement_count) AS total_engagements
FROM fact_social_posts f
JOIN dim_category ca ON ca.category_key = f.category_key
WHERE f.engagement_rate_pct IS NOT NULL
GROUP BY ca.category
ORDER BY average_post_er_pct DESC;

-- 8. Platform comparison.
SELECT p.platform, COUNT(*) AS posts,
       ROUND(AVG(f.engagement_rate_pct), 4) AS average_post_er_pct,
       ROUND(SUM(f.engagement_count) / NULLIF(SUM(f.views), 0) * 100, 4) AS weighted_er_pct
FROM fact_social_posts f
JOIN dim_platform p ON p.platform_key = f.platform_key
WHERE f.engagement_rate_pct IS NOT NULL
GROUP BY p.platform
ORDER BY average_post_er_pct DESC;

-- 9. Viral outliers: compare flagged and non-flagged posts without deleting either group.
SELECT is_viral_outlier, COUNT(*) AS posts, AVG(views) AS average_views,
       AVG(engagement_rate_pct) AS average_post_er_pct
FROM fact_social_posts
WHERE engagement_rate_pct IS NOT NULL
GROUP BY is_viral_outlier;

-- 10. Monthly trend.
SELECT d.year_month, COUNT(*) AS posts,
       SUM(f.views) AS views,
       ROUND(AVG(f.engagement_rate_pct), 4) AS average_post_er_pct
FROM fact_social_posts f
JOIN dim_date d ON d.date_key = f.date_key
WHERE f.engagement_rate_pct IS NOT NULL
GROUP BY d.year_month
ORDER BY d.year_month;
