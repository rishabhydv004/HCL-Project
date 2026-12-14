# Methodology and Limitations

## Method

1. Generate a seeded synthetic CSV so results are reproducible.
2. Introduce controlled data-quality defects for the cleaning demonstration.
3. Standardize fields and parse timestamps.
4. Remove duplicate post IDs, non-active records, invalid timestamps, missing required dimensions, missing metric rows and negative metric rows.
5. Retain zero-view posts and set their engagement rate to NULL.
6. Calculate engagement count and rate for posts with views greater than zero.
7. Flag high-view outliers using a 1.5 x IQR upper fence on log1p(views); retain these rows.
8. Produce rankings, summary KPIs, charts and a 10-post verification sample.
9. Export date, platform, creator, content and category dimensions plus a post fact table for Power BI.
10. Load the cleaned staging CSV into Oracle and populate the relational star schema.

## Limitations

- All accounts, posts and metrics are fictional.
- The synthetic posting patterns are intentionally structured to make the analytical workflow demonstrable.
- Best-day and best-hour results are not causal and must not be generalized to a real account.
- Platform-specific engagement definitions can differ. This project uses one stated formula for internal consistency.
- The SQL and Power BI stages require locally installed Oracle tools and Power BI Desktop respectively.
