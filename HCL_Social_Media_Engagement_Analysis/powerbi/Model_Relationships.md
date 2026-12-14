# Power BI Semantic Model

Import the six CSV files from `data/powerbi_model/` as six separate tables. Rename them exactly as shown below if Power BI adds suffixes.

| One-side dimension | Key | Many-side fact table | Key | Cardinality |
|---|---|---|---|---|
| DimDate | date_key | FactSocialPosts | date_key | One-to-many |
| DimPlatform | platform_key | FactSocialPosts | platform_key | One-to-many |
| DimCreator | creator_key | FactSocialPosts | creator_key | One-to-many |
| DimContent | content_key | FactSocialPosts | content_key | One-to-many |
| DimCategory | category_key | FactSocialPosts | category_key | One-to-many |

Use single-direction filtering from each dimension to `FactSocialPosts`. Do not create relationships between dimensions. Set `DimDate[calendar_date]` to Date, `FactSocialPosts[post_datetime]` to Date/Time, metric columns to Whole Number, and `engagement_rate_pct` to Decimal Number. Format the engagement-rate measures as Percentage only if you change the stored values from 0-100 to 0-1; the supplied rate is already expressed as percent points, so use a numeric format with a `%` suffix or divide by 100 for a Power BI percentage data type.

Mark `DimDate` as the date table using `calendar_date`. Sort `DimDate[month_name]` by `month_num` and `DimDate[day_name]` by `day_of_week_num`.
