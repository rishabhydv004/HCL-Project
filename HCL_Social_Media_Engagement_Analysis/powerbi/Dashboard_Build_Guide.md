# Power BI Dashboard Build Guide

## 1. Load the model

1. Open Power BI Desktop.
2. Select **Get data > Text/CSV** and import all six CSVs from `data/powerbi_model/`.
3. In Model view, create the five one-to-many relationships listed in `Model_Relationships.md`.
4. Set data types and sort `month_name` by `month_num` and `day_name` by `day_of_week_num`.
5. Open `DAX_Measures.dax` and create each measure in the `FactSocialPosts` table (Modeling > New measure).
6. Select **View > Themes > Browse for themes** and import `PowerBI_Theme.json`.

## 2. Page 1 - Overview

- Header: `Social Media Engagement Analysis | Sports & Entertainment`.
- Slicers across the top: `DimDate[calendar_date]` (Between), `DimPlatform[platform]`, `DimCategory[category]`, `DimContent[content_type]`.
- KPI cards: `Total Posts`, `Total Views`, `Total Engagements`, `Average Post Engagement Rate %`, `Weighted Engagement Rate %`.
- Clustered bar: Axis `DimContent[content_type]`, Values `Average Post Engagement Rate %`.
- Line chart: Axis `DimDate[calendar_date]`, Values `Average Post Engagement Rate %`.
- Matrix heatmap: Rows `DimDate[day_name]`, Columns `FactSocialPosts[post_hour]`, Values `Average Post Engagement Rate %`; apply background conditional formatting.
- Table: `post_id`, platform, category, content type, views, engagement count, engagement rate, viral flag; sort by engagement rate descending and apply Top N = 10.

## 3. Page 2 - Content and Platform

- KPI cards for posts, views, engagements and weighted rate.
- Bar chart: average ER by content type.
- Clustered column chart: average ER by category, legend by platform.
- Scatter chart: X = views, Y = engagement rate, Details = post_id, Legend = content type. Consider a log axis for views.
- Table of top 10 posts.

## 4. Page 3 - Posting Time

- Matrix: day name by posting hour, value = average post ER, conditional formatting scale.
- Bar chart: average ER by day name.
- Column chart: average ER by posting hour.
- Line chart: monthly average post ER.

## 5. Drill-through

Create a page named `Post Detail`. Add `post_id` to the Drill-through field well. Add cards for views, engagements and ER, plus a table of the individual post metrics. On the Top Posts table, users can right-click a post and select Drill through > Post Detail.

## 6. Save and validate

Save as `Social_Media_Engagement_Analysis.pbix` inside this folder. Test every slicer, inspect zero-view rows (blank ER), and confirm that viral outliers remain available with the `Y` flag. The PNG `Dashboard_Layout_Wireframe.png` is a visual placement reference, not a PBIX file.

**Important delivery note:** This project package includes the Power BI model data, DAX measures, theme and build instructions. A genuine `.pbix` file must be saved from Power BI Desktop; creating a native PBIX binary is not supported in this execution environment. Do not rename a PNG or CSV to `.pbix`.
