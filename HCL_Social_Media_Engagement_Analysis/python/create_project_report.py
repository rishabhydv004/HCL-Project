from pathlib import Path
import json
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
OUT = DOCS / "Project_Report.docx"
summary = json.loads((ROOT / "outputs" / "analysis_summary.json").read_text(encoding="utf-8"))
quality = json.loads((ROOT / "outputs" / "data_quality_report.json").read_text(encoding="utf-8"))

NAVY = "17365D"
BLUE = "D9EAF7"
LIGHT = "F2F6FA"
DARK = "263746"


def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def set_cell_text(cell, text, bold=False, color=None, size=9):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run(str(text))
    r.bold = bold
    r.font.size = Pt(size)
    if color:
        r.font.color.rgb = RGBColor.from_string(color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def add_table(doc, headers, rows, widths=None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    for i, head in enumerate(headers):
        set_cell_text(table.rows[0].cells[i], head, bold=True, color="FFFFFF", size=8.5)
        shade(table.rows[0].cells[i], NAVY)
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            set_cell_text(cells[i], value, size=8.3)
            if len(table.rows) % 2 == 0:
                shade(cells[i], LIGHT)
    if widths:
        for row in table.rows:
            for idx, width in enumerate(widths):
                row.cells[idx].width = Inches(width)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
    return table


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    p.add_run(text)
    return p


def heading(doc, text, level=1):
    p = doc.add_heading(text, level=level)
    p.paragraph_format.keep_with_next = True
    return p


doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(0.65)
sec.bottom_margin = Inches(0.65)
sec.left_margin = Inches(0.72)
sec.right_margin = Inches(0.72)

# Base typography and heading palette.
styles = doc.styles
styles["Normal"].font.name = "Aptos"
styles["Normal"].font.size = Pt(9.5)
styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "Aptos")
styles["Normal"].paragraph_format.space_after = Pt(5)
for style_name, size in [("Title", 26), ("Heading 1", 16), ("Heading 2", 12), ("Heading 3", 10)]:
    st = styles[style_name]
    st.font.name = "Aptos Display" if style_name in ("Title", "Heading 1") else "Aptos"
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = RGBColor.from_string(NAVY)
    st._element.rPr.rFonts.set(qn("w:eastAsia"), st.font.name)

# Header / footer.
header = sec.header.paragraphs[0]
header.text = "HCL PYTHON TRAINING PROJECT  |  SOCIAL MEDIA ENGAGEMENT ANALYSIS"
header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
for run in header.runs:
    run.font.size = Pt(7.5); run.font.color.rgb = RGBColor(100, 115, 130)
footer = sec.footer.paragraphs[0]
footer.text = "Rishabh Yadav  |  Roll No. 2500320100923  |  Section 26"
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
for run in footer.runs:
    run.font.size = Pt(8); run.font.color.rgb = RGBColor(100, 115, 130)

# Cover page.
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(70)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("HCL PYTHON TRAINING PROJECT")
r.bold = True; r.font.size = Pt(14); r.font.color.rgb = RGBColor.from_string(NAVY)

p = doc.add_paragraph(style="Title")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(18)
p.add_run("Social Media Engagement\nAnalysis")

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Sports & Entertainment")
r.font.size = Pt(16); r.font.color.rgb = RGBColor(76, 103, 128)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(40)
for label, value in [
    ("Submitted by", "Rishabh Yadav"),
    ("Roll Number", "2500320100923"),
    ("Section", "26"),
    ("Training", "HCL Python Training"),
]:
    rr = p.add_run(f"{label}: {value}\n")
    rr.font.size = Pt(12)
    rr.font.color.rgb = RGBColor.from_string(DARK)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(42)
r = p.add_run("DATA DISCLOSURE")
r.bold = True; r.font.color.rgb = RGBColor.from_string(NAVY); r.font.size = Pt(10)
p = doc.add_paragraph("The dataset in this submission is synthetic and fictional. It was generated for reproducible training and is not actual YouTube or Instagram analytics.")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.left_indent = Inches(0.7)
p.paragraph_format.right_indent = Inches(0.7)
for run in p.runs:
    run.italic = True; run.font.size = Pt(9); run.font.color.rgb = RGBColor(90, 100, 110)

doc.add_page_break()

# Abstract and overview.
heading(doc, "Abstract", 1)
doc.add_paragraph(
    "This project demonstrates an end-to-end data analytics workflow for sports and entertainment social-media posts. "
    "Python and Pandas are used to clean a reproducible synthetic dataset, calculate and verify engagement rate, "
    "identify viral-view outliers and perform exploratory analysis. Oracle SQL scripts define a staging area and a "
    "star schema for reporting. Power BI assets provide the model CSVs, DAX measures, theme and report build guide. "
    "The findings are illustrative because the included observations are fictional."
)
heading(doc, "1. Problem Statement", 1)
doc.add_paragraph(
    "Sports and entertainment publishers create posts in different formats and at different times. A consistent "
    "measurement workflow is needed to compare interactions, content formats, categories, platforms and posting time. "
    "This project applies one documented KPI formula, handles data-quality issues explicitly and prepares the results "
    "for interactive business reporting."
)
heading(doc, "2. Objectives", 1)
for item in [
    "Generate a reproducible dataset with controlled quality issues for training.",
    "Clean the data using Python, Pandas and NumPy.",
    "Calculate engagement rate and verify the formula for 10 posts.",
    "Rank content types and compare platform, category, posting day and hour.",
    "Create an Oracle SQL star schema with analytical queries and views.",
    "Prepare an interactive Power BI model and dashboard specification.",
]: bullet(doc, item)

heading(doc, "3. Technology Stack", 1)
add_table(doc, ["Technology", "Role in the project"], [
    ("Python", "Pipeline orchestration, cleaning and analysis"),
    ("Pandas / NumPy", "Tabular transformations, metric calculations and data validation"),
    ("Matplotlib", "Exploratory charts"),
    ("Oracle SQL", "Staging table, dimensions, fact table, queries and views"),
    ("Power BI", "Interactive dashboard, slicers, KPI cards and drill-through"),
    ("GitHub", "Version control and project sharing"),
])

# Method, KPI, quality.
heading(doc, "4. Dataset and Methodology", 1)
doc.add_paragraph(
    f"The raw CSV contains {quality['rows_read']:,} rows. The generator uses a fixed random seed so that the dataset "
    "can be regenerated consistently. The included platforms are YouTube and Instagram; categories are Sports and "
    "Entertainment; content types are Video, Short, Reel, Image and Carousel. The metrics are views, likes, comments, shares and saves."
)
heading(doc, "4.1 Engagement-rate definition", 2)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("ER (%) = (Likes + Comments + Shares + Saves) / Views x 100")
r.bold = True; r.font.size = Pt(12); r.font.color.rgb = RGBColor.from_string(NAVY)
doc.add_paragraph(
    "Example: 800 likes + 100 comments + 50 shares + 50 saves = 1,000 engagements. With 10,000 views, "
    "ER = 1,000 / 10,000 x 100 = 10%. For zero views, ER is undefined and is stored as blank/NULL."
)
heading(doc, "4.2 Related KPIs", 2)
add_table(doc, ["KPI", "Definition"], [
    ("Total Posts", "Count of cleaned active post records, including zero-view rows."),
    ("Total Engagements", "Sum of likes, comments, shares and saves."),
    ("Average Post ER", "Arithmetic mean of valid post-level engagement rates."),
    ("Weighted ER", "Total engagements / total views x 100."),
    ("Best Posting Day", "Highest mean post ER for a day group containing at least 50 valid posts."),
    ("Best Posting Hour", "Highest mean post ER for an hour group containing at least 25 valid posts."),
    ("Viral Outlier", "High-view record above the log1p(views) 1.5 x IQR upper fence."),
])
heading(doc, "4.3 Cleaning rules", 2)
add_table(doc, ["Issue", "Treatment"], [
    ("Duplicate post IDs", "Keep the first record and count removed duplicates."),
    ("Deleted / non-active rows", "Exclude from active-post analysis."),
    ("Invalid timestamps / missing required dimensions", "Exclude and count separately."),
    ("Missing or negative engagement metrics", "Exclude; do not silently invent missing metrics."),
    ("Zero views", "Retain; set ER to NULL because the denominator is zero."),
    ("Viral-view outliers", "Flag and retain; use the flag for separate comparisons."),
])

# Data quality details.
heading(doc, "5. Data Quality Results", 1)
quality_rows = [
    ("Rows read", quality["rows_read"]),
    ("Duplicate post IDs removed", quality["duplicate_post_ids_removed"]),
    ("Deleted/non-active records excluded", quality["deleted_or_non_active_rows_excluded"]),
    ("Invalid timestamp rows removed", quality["invalid_datetime_rows_removed"]),
    ("Missing required dimensions removed", quality["missing_required_dimension_rows_removed"]),
    ("Missing metric rows removed", quality["missing_metric_rows_removed"]),
    ("Negative metric rows removed", quality["negative_metric_rows_removed"]),
    ("Clean rows written", quality["clean_rows_written"]),
    ("Zero-view rows retained", quality["zero_view_rows_retained"]),
    ("Viral outliers flagged and retained", quality["viral_outliers_flagged_and_retained"]),
]
add_table(doc, ["Quality check", "Count"], quality_rows)
doc.add_paragraph(
    "The cleaning process is auditable because every exclusion category is counted. The numeric result is based on "
    "the generated synthetic raw file and will be reproducible when the supplied pipeline is run with its fixed seed."
)

# Analysis results.
heading(doc, "6. Analysis Results", 1)
add_table(doc, ["Metric", "Computed result"], [
    ("Clean posts", f"{summary['clean_post_rows']:,}"),
    ("Posts with defined ER", f"{summary['posts_with_defined_engagement_rate']:,}"),
    ("Total views", f"{summary['total_views']:,}"),
    ("Total engagements", f"{summary['total_engagements']:,}"),
    ("Average post ER", f"{summary['average_post_engagement_rate_pct']:.2f}%"),
    ("Weighted ER", f"{summary['weighted_engagement_rate_pct']:.2f}%"),
    ("Best posting day", f"{summary['best_posting_day']} ({summary['best_posting_day_average_er_pct']:.2f}%; n={summary['best_posting_day_sample_size']})"),
    ("Best posting hour", f"{summary['best_posting_hour_24h']:02d}:00 ({summary['best_posting_hour_average_er_pct']:.2f}%; n={summary['best_posting_hour_sample_size']})"),
    ("Top content type", f"{summary['top_content_type']} ({summary['top_content_type_average_er_pct']:.2f}%)"),
])
heading(doc, "6.1 Content-type ranking", 2)
content_rows = []
for index, item in enumerate(summary["content_type_ranking"], 1):
    content_rows.append((index, item["content_type"], item["posts"], f"{item['average_er_pct']:.2f}%"))
add_table(doc, ["Rank", "Content type", "Posts", "Average post ER"], content_rows)
heading(doc, "6.2 Category and platform comparison", 2)
comp_rows = []
for item in summary["category_ranking"]:
    comp_rows.append(("Category", item["category"], item["posts"], f"{item['average_er_pct']:.2f}%"))
for item in summary["platform_ranking"]:
    comp_rows.append(("Platform", item["platform"], item["posts"], f"{item['average_er_pct']:.2f}%"))
add_table(doc, ["Comparison", "Group", "Posts", "Average post ER"], comp_rows)
doc.add_page_break()

# Architecture and dashboard.
heading(doc, "7. Data Model and Reporting Architecture", 1)
doc.add_paragraph(
    "The Oracle and Power BI reporting layer uses a star schema. FactSocialPosts stores post-level numeric measures "
    "and foreign keys. DimDate, DimPlatform, DimCreator, DimContent and DimCategory store descriptive attributes. "
    "Each dimension has a one-to-many relationship to the fact table."
)
img_path = DOCS / "Star_Schema_Diagram.png"
if img_path.exists():
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(img_path), width=Inches(6.5))
    cap = doc.add_paragraph("Figure 1. Star-schema design for the reporting model.")
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in cap.runs:
        run.italic = True; run.font.size = Pt(8)
heading(doc, "7.1 Power BI dashboard pages", 2)
add_table(doc, ["Page", "Main visuals"], [
    ("Overview", "KPI cards, content-type ranking, engagement trend, day-hour heatmap and top 10 post table."),
    ("Content and Platform", "Category/platform comparison, content-type analysis, views-versus-ER scatter chart and post details."),
    ("Posting Time", "Posting-day bar chart, posting-hour chart, day-hour matrix and monthly ER trend."),
    ("Post Detail", "Drill-through page filtered by post_id with post metrics and viral flag."),
])
doc.add_paragraph(
    "Slicers: calendar date, platform, category and content type. Drill-through: right-click a post in the Top Posts "
    "table and navigate to the Post Detail page. The supplied Power BI folder contains DAX measures, theme JSON, "
    "relationship notes, build guide and a dashboard layout wireframe. The native PBIX must be saved from Power BI Desktop."
)

# SQL and validation.
doc.add_page_break()
heading(doc, "8. Oracle SQL Implementation", 1)
for item in [
    "01_create_schema.sql creates the staging table, five dimensions and the fact table with primary/foreign-key constraints.",
    "02_load_dimensions_and_facts.sql loads unique dimension members and inserts fact rows without duplicating existing post IDs.",
    "03_analysis_queries.sql contains KPI, top-post, content, posting-time, category, platform, viral-outlier and monthly-trend queries.",
    "04_create_views.sql creates reusable post KPI, content engagement and posting-time views.",
]: bullet(doc, item)
heading(doc, "9. Validation", 1)
doc.add_paragraph(
    "The file `outputs/engagement_rate_verification_10_posts.csv` independently recalculates the documented formula "
    "for the 10 highest-rate eligible posts. The Python analysis script asserts that the formula difference is within "
    "the six-decimal precision used in the cleaned CSV. The JSON outputs preserve the computed KPI and data-quality summary."
)

# Conclusion.
heading(doc, "10. Conclusion", 1)
doc.add_paragraph(
    "The project demonstrates a complete data analytics process, from reproducible dataset generation and Python "
    "cleaning to Oracle dimensional modeling and a Power BI dashboard specification. The calculation is documented, "
    "zero-view records are handled correctly, and viral outliers are retained with a flag. The observed Saturday, "
    "20:00 and Carousel results are findings from the included synthetic sample only. A real-world deployment would "
    "need authorized platform exports and account-specific validation."
)
heading(doc, "11. How to Run", 1)
for item in [
    "Install Python dependencies with `pip install -r requirements.txt`.",
    "Run `python python/run_pipeline.py` from the project root.",
    "Follow `sql/Oracle_Load_Instructions.md` to import the clean CSV and run the Oracle scripts.",
    "Follow `powerbi/Dashboard_Build_Guide.md` to build and save the native Power BI report.",
]: bullet(doc, item)

# Save metadata.
doc.core_properties.title = "Social Media Engagement Analysis - Sports and Entertainment"
doc.core_properties.subject = "HCL Python Training Project"
doc.core_properties.author = "Rishabh Yadav"
doc.core_properties.keywords = "Python, Pandas, Oracle SQL, Power BI, Social Media Analytics"
doc.save(OUT)
print(f"Saved {OUT}")
