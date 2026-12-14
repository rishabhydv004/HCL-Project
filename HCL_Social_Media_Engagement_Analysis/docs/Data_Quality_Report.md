# Data Quality Report

**Dataset:** Synthetic / fictional sports and entertainment social-media posts.

## Processing summary

- **Dataset Type:** Synthetic / fictional training dataset
- **Rows Read:** 1657
- **Duplicate Post Ids Removed:** 12
- **Deleted Or Non Active Rows Excluded:** 18
- **Invalid Datetime Rows Removed:** 3
- **Missing Required Dimension Rows Removed:** 3
- **Missing Metric Rows Removed:** 6
- **Negative Metric Rows Removed:** 3
- **Clean Rows Written:** 1612
- **Zero View Rows Retained:** 12
- **Rows With Defined Engagement Rate:** 1600
- **Viral Outliers Flagged And Retained:** 32
- **Viral Outlier Upper View Fence Iqr Log Scale:** 140419.66
- **Outlier Method:** 1.5 x IQR upper fence applied to log1p(views); records flagged, not removed
- **Engagement Rate Formula:** (likes + comments + shares + saves) / views * 100
- **Zero View Policy:** Retain row; engagement_rate_pct is blank/NULL because division by zero is undefined.

## Cleaning decisions

1. Duplicate `post_id` values: keep the first occurrence and remove later copies.
2. Deleted or non-active records: exclude from active-post performance analysis.
3. Invalid timestamps, missing required dimensions, missing metric values, and negative metrics: exclude and count in this report.
4. Zero-view records: retain for auditability; calculate the engagement rate as blank/NULL.
5. Viral outliers: flag using the upper 1.5 x IQR fence on log-transformed views; do not delete them.
6. Engagement rate: calculate from likes, comments, shares and saves divided by views, multiplied by 100.

## Limitations

The dataset is artificially generated for training. The quality counts demonstrate the cleaning pipeline and must not be described as platform-reported facts.
