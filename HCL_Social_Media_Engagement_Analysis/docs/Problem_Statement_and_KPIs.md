# Problem Statement and KPI Definitions

## Project identity

- **Project:** Social Media Engagement Analysis - Sports & Entertainment
- **Student:** Rishabh Yadav
- **Roll No.:** 2500320100923
- **Section:** 26
- **Training:** HCL Python Training

## Problem statement

Sports and entertainment publishers use several content formats and posting schedules. A consistent analytical workflow is needed to compare post-level interactions, identify content formats with stronger engagement, and explore differences by category, platform, day and hour. The project creates a repeatable pipeline that cleans post-level data, applies a documented engagement-rate formula, verifies calculations, stores the data in an Oracle star schema, and presents findings in Power BI.

## Scope

The included dataset contains fictional YouTube and Instagram posts in Sports and Entertainment categories. Content types are Video, Short, Reel, Image and Carousel. Each row contains views, likes, comments, shares and saves. A small set of intentional errors is included to demonstrate data cleaning and data-quality reporting.

## KPI definitions

| KPI | Definition | Notes |
|---|---|---|
| Total Posts | Count of cleaned active post records | Includes zero-view posts; excludes deleted and invalid records. |
| Total Views | Sum of views | Zero-view rows contribute zero. |
| Total Engagements | Likes + comments + shares + saves, summed across posts | Four interaction types are included consistently. |
| Engagement Rate per Post (%) | (Likes + comments + shares + saves) / views x 100 | Defined only when views > 0. |
| Average Post Engagement Rate (%) | Arithmetic mean of valid post-level rates | Gives each valid post equal weight. |
| Weighted Engagement Rate (%) | Total engagements / total views x 100 | Large-view posts have more influence. |
| Best Posting Day | Day with highest average post ER | Groups with fewer than 50 valid posts are excluded. |
| Best Posting Hour | Hour with highest average post ER | Groups with fewer than 25 valid posts are excluded. |
| Top Content Type | Content type with highest average post ER | Based on valid post-level ER. |
| Viral Outlier Count | Number of rows above the log-view IQR upper fence | Flagged and retained; not removed. |

## Engagement-rate formula

\[
ER(\%) = \frac{Likes + Comments + Shares + Saves}{Views} \times 100
\]

Example: 800 likes + 100 comments + 50 shares + 50 saves = 1,000 engagements. With 10,000 views, ER = 1,000 / 10,000 x 100 = 10%.

## Business questions

1. Which content type has the highest average post engagement rate?
2. Does Sports or Entertainment show higher average engagement in the sample?
3. Which platform has the higher average post ER in the sample?
4. Which day and hour show the highest average post ER, subject to minimum sample-size thresholds?
5. How do viral-view outliers differ from non-flagged posts?
6. Which 10 posts have the highest post-level engagement rates?

## Success criteria

- Data-quality rules are explicit and auditable.
- Zero-view posts are retained with undefined ER.
- Engagement-rate calculations are verified for 10 posts.
- Viral outliers are flagged, not silently deleted.
- Python analysis and Oracle SQL produce consistent metric definitions.
- Power BI includes slicers, drill-through and the required KPI visuals.
