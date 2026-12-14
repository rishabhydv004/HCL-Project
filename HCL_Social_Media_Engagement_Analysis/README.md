# Social Media Engagement Analysis - Sports & Entertainment

**HCL Python Training Project**  
**Student:** Rishabh Yadav  
**Roll No.:** 2500320100923  
**Section:** 26

> **Dataset disclosure:** The included posts and creator names are synthetic and fictional, generated for this training project. They are not scraped from YouTube or Instagram and do not represent actual platform analytics. This makes the project reproducible and avoids presenting assumed data as real-world evidence.

## 1. Project summary

This end-to-end analytics project demonstrates how Python can clean and analyze social-media post data, Oracle SQL can store and query the cleaned data in a star schema, and Power BI can present the resulting KPIs through slicers, drill-through and interactive visuals.

### Problem statement

Sports and entertainment teams publish posts in different formats and at different times. Without a consistent measurement approach, it is difficult to compare content performance and identify patterns in engagement. This project calculates a documented engagement-rate KPI, handles data-quality issues, ranks content formats, and analyzes posting day and hour.

### Objectives

- Build a reproducible CSV dataset with known data-quality edge cases.
- Clean data using Python and Pandas.
- Calculate engagement metrics with a documented formula.
- Verify the rate calculation for 10 posts.
- Analyze content type, category, platform, posting day and posting hour.
- Load a dimensional model into Oracle SQL.
- Build a Power BI dashboard from star-schema CSV files.
- Record quality decisions, findings and limitations.

## 2. Technology stack

- Python 3.10+; Pandas, NumPy, Matplotlib
- Oracle Database 12c+ / SQL Developer (for the SQL stage)
- Power BI Desktop (for the native `.pbix` report)
- Git and GitHub (for version control and submission)

## 3. Project structure

```text
HCL_Social_Media_Engagement_Analysis/
├── data/
│   ├── raw/social_media_posts_raw.csv
│   ├── processed/social_media_posts_clean.csv
│   └── powerbi_model/                 # 5 dimensions + 1 fact CSV
├── python/
│   ├── generate_synthetic_dataset.py
│   ├── clean_posts.py
│   ├── analyze_posts.py
│   ├── build_powerbi_model.py
│   ├── create_diagrams.py
│   └── run_pipeline.py
├── sql/
│   ├── 01_create_schema.sql
│   ├── 02_load_dimensions_and_facts.sql
│   ├── 03_analysis_queries.sql
│   ├── 04_create_views.sql
│   ├── 05_social_posts.ctl
│   └── Oracle_Load_Instructions.md
├── powerbi/
│   ├── DAX_Measures.dax
│   ├── PowerBI_Theme.json
│   ├── Model_Relationships.md
│   ├── Dashboard_Build_Guide.md
│   └── Dashboard_Layout_Wireframe.png
├── docs/
│   ├── Project_Report.docx
│   ├── Problem_Statement_and_KPIs.md
│   ├── Data_Quality_Report.md
│   ├── Insights_Summary.md
│   ├── Dataset_Card_and_Data_Dictionary.md
│   ├── Methodology_and_Limitations.md
│   ├── Viva_Questions_and_Answers.md
│   ├── Demo_Video_Script.md
│   ├── GitHub_Submission_Instructions.md
│   └── Star_Schema_Diagram.png
└── outputs/
    ├── analysis_summary.json
    ├── data_quality_report.json
    ├── top_10_posts.csv
    ├── engagement_rate_verification_10_posts.csv
    └── charts/
```

## 4. Run the Python pipeline

Open a terminal in the project root. Create and activate a virtual environment if desired.

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python python\run_pipeline.py
```

macOS/Linux:

```bash
source .venv/bin/activate
pip install -r requirements.txt
python python/run_pipeline.py
```

The pipeline regenerates the raw dataset, cleans it, runs EDA and the 10-post formula verification, and exports the Power BI star-schema CSVs. All random data generation is seeded for repeatability. To rebuild the star-schema diagram and dashboard wireframe, run `python python/create_diagrams.py`. To regenerate the Word report after changing the dataset, run `python python/create_project_report.py`.

## 5. Engagement-rate KPI

For each post with views greater than zero:

\[
\text{Engagement Rate (\%)} = \frac{\text{Likes + Comments + Shares + Saves}}{\text{Views}} \times 100
\]

A zero-view post is retained but its engagement rate is blank/NULL because division by zero is undefined. The project reports both:

- **Average post ER:** arithmetic mean of eligible post-level engagement rates.
- **Weighted ER:** total engagements divided by total views, multiplied by 100.

These metrics answer different questions and should not be interchanged.

## 6. Current computed results

The included generated dataset currently contains 1,657 raw rows and 1,612 cleaned rows. It retains 12 zero-view posts with blank engagement rates and flags 32 viral-view outliers without deleting them. See `docs/Insights_Summary.md` and the JSON reports for the exact computed KPIs and rankings.

All reported performance results are illustrative because the dataset is synthetic.

## 7. Oracle SQL workflow

Follow `sql/Oracle_Load_Instructions.md`:

1. Create the staging table and star-schema tables by running `01_create_schema.sql`.
2. Import `data/processed/social_media_posts_clean.csv` into `STG_SOCIAL_POSTS`.
3. Run `02_load_dimensions_and_facts.sql`.
4. Run the analytical statements in `03_analysis_queries.sql`.
5. Create reporting views using `04_create_views.sql`.

## 8. Power BI workflow

Power BI files are in `powerbi/`; model CSVs are in `data/powerbi_model/`.

1. Import all six model CSVs into Power BI Desktop.
2. Create the five one-to-many relationships described in `powerbi/Model_Relationships.md`.
3. Add measures from `powerbi/DAX_Measures.dax`.
4. Import `powerbi/PowerBI_Theme.json`.
5. Build the report using `powerbi/Dashboard_Build_Guide.md`.
6. Save the native report as `powerbi/Social_Media_Engagement_Analysis.pbix`.

**PBIX note:** The project package supplies all model data, DAX, theme and layout instructions, but it does not contain a fabricated `.pbix`. A genuine PBIX must be saved from Power BI Desktop on a machine where Power BI is installed.

## 9. Validation

- `outputs/engagement_rate_verification_10_posts.csv` independently recalculates the ER formula for 10 top-rate posts.
- `outputs/data_quality_report.json` records each quality-control count.
- `outputs/analysis_summary.json` stores computed KPIs and winners.
- The Python pipeline includes assertions so that formula verification fails loudly if the calculation changes unexpectedly.

## 10. Limitations and ethical use

- The data is synthetic, not platform-authorized or collected from real accounts.
- Posting-time patterns are descriptive and do not prove causation.
- A real deployment would require consented, authorized exports from each platform, platform-specific metric definitions, and a consistent observation window.
- Engagement rates across platforms may not be directly comparable if denominator or interaction definitions differ.

## 11. Student submission details

- Name: Rishabh Yadav
- Roll No.: 2500320100923
- Section: 26
- Project: Social Media Engagement Analysis - Sports & Entertainment
- Training: HCL Python Training

## 12. Final portal checklist

- [ ] Upload project ZIP or GitHub repository URL.
- [ ] Upload `docs/Project_Report.docx`.
- [ ] Include raw and cleaned CSV datasets.
- [ ] Include Python scripts and requirements file.
- [ ] Include Oracle SQL scripts and load instructions.
- [ ] Build and add the native Power BI `.pbix` using the included guide.
- [ ] Record the demo using `docs/Demo_Video_Script.md` if the portal requires an MP4.
- [ ] Confirm the portal accepts synthetic training data and disclose that clearly.
