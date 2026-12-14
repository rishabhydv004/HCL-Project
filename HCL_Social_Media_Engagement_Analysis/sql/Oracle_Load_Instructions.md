# Oracle SQL Setup and Load Instructions

1. Create or connect to an Oracle schema using SQL Developer.
2. Run `01_create_schema.sql` once to create the staging table, dimensions and fact table.
3. Import `data/processed/social_media_posts_clean.csv` into `STG_SOCIAL_POSTS` in SQL Developer. Choose **Import Data**, use the first row as headers, and map the fields in the same order as the staging table. The `engagement_rate_pct` field is blank for zero-view records; import those values as NULL.
4. Alternatively, run SQL*Loader from the project root with a local Oracle client installed:

   ```bash
   sqlldr USERNAME/PASSWORD@SERVICE control=sql/05_social_posts.ctl data=data/processed/social_media_posts_clean.csv log=outputs/sqlldr.log bad=outputs/sqlldr.bad
   ```

   Replace the connection placeholders locally. Never commit credentials to GitHub. If your SQL*Loader version does not accept the `INFILE` path in the control file together with the command-line `data` argument, edit the `INFILE` line to the local absolute path and omit the `data=` argument.

5. Run `02_load_dimensions_and_facts.sql` to populate the star schema.
6. Run `03_analysis_queries.sql` for the required analysis and `04_create_views.sql` to create reporting views.
7. Verify that the row count in `FACT_SOCIAL_POSTS` matches the cleaned active rows (1,612 for the included generated dataset).

**Note:** The sample data is synthetic. It is intended for SQL practice and demonstration, not production decisions.
