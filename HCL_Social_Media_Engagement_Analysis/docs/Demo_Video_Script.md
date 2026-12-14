# Demo Video Script (3-5 minutes)

**Opening (20 seconds)**  
Hello, my name is Rishabh Yadav, Roll Number 2500320100923, Section 26. This is my HCL Python Training project, Social Media Engagement Analysis for Sports and Entertainment.

**Problem and data (40 seconds)**  
The aim is to analyze social-media post performance by content type, category, platform and posting time. The included CSV is synthetic training data, not real YouTube or Instagram analytics. It intentionally includes duplicates, deleted records, missing data, negative values, zero views and viral-view outliers.

**Python cleaning (60 seconds)**  
Show `python/run_pipeline.py`. Explain that Pandas removes duplicate IDs, excludes deleted and invalid rows, retains zero-view rows with a blank engagement rate, and flags viral outliers rather than deleting them. Show the data-quality report and the 10-post formula verification file.

**Analysis findings (45 seconds)**  
Open `docs/Insights_Summary.md` and selected charts from `outputs/charts/`. Explain the difference between average post engagement rate and weighted engagement rate. Clearly say that results are generated from synthetic data.

**Oracle SQL (45 seconds)**  
Show the star-schema diagram and SQL scripts. Explain the staging table, five dimensions, fact table, analytical queries and reporting views.

**Power BI (60-90 seconds)**  
Open the Power BI report created from the supplied six model CSVs. Demonstrate the date, platform, category and content-type slicers. Show KPI cards, content ranking, posting-time heatmap, top-posts table and Post Detail drill-through.

**Closing (15 seconds)**  
The project demonstrates a complete analytics workflow using Python, Oracle SQL and Power BI. Thank you.

## Recording checklist

- Show the project title and student details.
- Show that the dataset is labelled synthetic.
- Show the Python pipeline completing successfully.
- Show the 10-post engagement-rate verification output.
- Show Oracle schema and at least two analytical queries.
- Show Power BI slicers and drill-through.
- Keep the video understandable and avoid showing passwords or personal credentials.
