# HCL Python Training Project - Viva Questions and Answers

### 1. What is the objective of this project?
To analyze sports and entertainment social-media posts, clean the dataset with Python, calculate engagement rate, query it in Oracle SQL, and present the results through a Power BI dashboard.

### 2. Why did you use Python?
Python provides libraries such as Pandas and NumPy for data cleaning, transformation and analysis, and Matplotlib for visualizations.

### 3. What is Pandas?
Pandas is a Python library for working with tabular data using Series and DataFrame structures.

### 4. What is data cleaning?
It is the process of detecting and handling issues such as duplicates, missing values, invalid dates, deleted records and invalid metric values before analysis.

### 5. What is the engagement-rate formula?
(Likes + Comments + Shares + Saves) / Views x 100. The rate is undefined when views are zero.

### 6. Why is zero views different from zero engagement rate?
When views are zero the denominator is zero, so the rate cannot be calculated. A zero rate would incorrectly imply a defined rate with no interactions.

### 7. What is an outlier?
An observation far from the bulk of the data. This project flags high-view posts using the 1.5 x IQR upper fence on log-transformed views.

### 8. Why are viral posts not deleted?
They may represent meaningful performance. Keeping a flag allows comparison while avoiding silent loss of high-performing posts.

### 9. What is the difference between average post ER and weighted ER?
Average post ER averages individual post rates equally. Weighted ER divides total interactions by total views and gives higher-view posts greater influence.

### 10. What is a primary key?
A column or set of columns that uniquely identifies each row in a table.

### 11. What is a foreign key?
A column that references a key in another table and helps enforce referential integrity.

### 12. What is a star schema?
A dimensional model with a central fact table connected to descriptive dimension tables.

### 13. What is a SQL view?
A named query stored in the database that can simplify repeated reporting queries.

### 14. What is a KPI?
A key performance indicator, a measurable value used to track performance against an objective.

### 15. Why use Power BI?
Power BI provides interactive reports, slicers, drill-through and visuals that help users explore patterns without manually running each query.

### 16. What are slicers?
Interactive report controls that filter visuals by fields such as date, platform, category or content type.

### 17. What is drill-through?
A Power BI feature that navigates from a summary visual to a detail page filtered to the selected data point.

### 18. How did you find the best posting day?
I grouped valid post-level engagement rates by day name, calculated the average, required at least 50 posts per group, and selected the highest average.

### 19. How did you find the best posting hour?
I grouped valid post-level engagement rates by hour, required at least 25 posts per group, and selected the highest average.

### 20. What are the main limitations?
The dataset is synthetic, so results demonstrate the pipeline rather than real platform behavior. Posting-time patterns are descriptive and do not prove causation.
