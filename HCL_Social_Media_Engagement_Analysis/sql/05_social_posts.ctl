OPTIONS (SKIP=1, ERRORS=1000)
LOAD DATA
INFILE 'data/processed/social_media_posts_clean.csv'
APPEND INTO TABLE stg_social_posts
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"' TRAILING NULLCOLS
(
  post_id              CHAR(40),
  platform             CHAR(30),
  creator_name         CHAR(100),
  category             CHAR(40),
  content_type         CHAR(30),
  post_datetime        CHAR(19),
  post_date            CHAR(10),
  post_hour            INTEGER EXTERNAL,
  day_name             CHAR(12),
  views                INTEGER EXTERNAL,
  likes                INTEGER EXTERNAL,
  comments             INTEGER EXTERNAL,
  shares               INTEGER EXTERNAL,
  saves                INTEGER EXTERNAL,
  engagement_count     INTEGER EXTERNAL,
  engagement_rate_pct  DECIMAL EXTERNAL NULLIF engagement_rate_pct=BLANKS,
  is_viral_outlier     CHAR(1),
  post_status          CHAR(12)
)
