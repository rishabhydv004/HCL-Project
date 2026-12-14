from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
PBI = ROOT / "powerbi"
DOCS.mkdir(exist_ok=True)
PBI.mkdir(exist_ok=True)

# Star-schema relationship diagram.
fig, ax = plt.subplots(figsize=(12, 7))
ax.set_xlim(0, 12); ax.set_ylim(0, 8); ax.axis("off")

def box(x, y, w, h, title, fields, face="white", edge="#24415c"):
    patch = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.16,rounding_size=0.12", linewidth=1.7, edgecolor=edge, facecolor=face)
    ax.add_patch(patch)
    ax.text(x + w/2, y + h - 0.28, title, ha="center", va="top", fontsize=11, fontweight="bold")
    ax.text(x + 0.16, y + h - 0.62, "\n".join(fields), ha="left", va="top", fontsize=8.5, linespacing=1.35)

box(4.15, 2.55, 3.7, 3.0, "FACT_SOCIAL_POSTS", [
    "PK  post_id", "FK  date_key", "FK  platform_key", "FK  creator_key",
    "FK  content_key", "FK  category_key", "views, likes, comments",
    "shares, saves, engagement_count", "engagement_rate_pct, viral_flag"
], face="#e8f1fa", edge="#1e5b91")
box(0.35, 5.3, 2.55, 1.75, "DIM_DATE", ["PK  date_key", "calendar_date, year_month", "day_name, weekend_flag"])
box(4.7, 6.2, 2.55, 1.45, "DIM_PLATFORM", ["PK  platform_key", "platform"])
box(9.1, 5.3, 2.55, 1.75, "DIM_CREATOR", ["PK  creator_key", "creator_name"])
box(0.35, 0.55, 2.55, 1.75, "DIM_CONTENT", ["PK  content_key", "content_type"])
box(9.1, 0.55, 2.55, 1.75, "DIM_CATEGORY", ["PK  category_key", "category"])

connectors = [((2.9, 5.9), (4.15, 4.9)), ((5.95, 6.2), (5.95, 5.55)), ((9.1, 5.9), (7.85, 4.9)), ((2.9, 1.45), (4.15, 3.05)), ((9.1, 1.45), (7.85, 3.05))]
for start, end in connectors:
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=13, linewidth=1.4, color="#52697d", connectionstyle="arc3,rad=0.0"))
ax.text(6, 0.12, "One dimension row can relate to many fact rows (1-to-many).", ha="center", fontsize=9, color="#333333")
fig.suptitle("Social Media Engagement Analysis - Star Schema", fontsize=16, fontweight="bold", y=0.98)
fig.tight_layout()
fig.savefig(DOCS / "Star_Schema_Diagram.png", dpi=190, bbox_inches="tight")
plt.close(fig)

# Power BI report layout wireframe.
fig = plt.figure(figsize=(16, 9), facecolor="#f4f6f8")
fig.text(0.04, 0.94, "SOCIAL MEDIA ENGAGEMENT | SPORTS & ENTERTAINMENT", fontsize=19, fontweight="bold", color="#18324b")
fig.text(0.04, 0.905, "Overview page wireframe - add slicers for date, platform, category and content type", fontsize=10, color="#52697d")

# KPI cards.
kpis = [("TOTAL POSTS", "1.6K"), ("TOTAL VIEWS", "41.5M"), ("TOTAL ENGAGEMENTS", "2.73M"), ("AVG POST ER", "6.37%"), ("WEIGHTED ER", "6.58%")]
for i, (label, value) in enumerate(kpis):
    x = 0.04 + i * 0.187
    ax = fig.add_axes([x, 0.77, 0.165, 0.105])
    ax.set_facecolor("white")
    for spine in ax.spines.values(): spine.set_color("#d3dce4")
    ax.set_xticks([]); ax.set_yticks([])
    ax.text(0.08, 0.68, label, transform=ax.transAxes, fontsize=8, color="#52697d", fontweight="bold")
    ax.text(0.08, 0.20, value, transform=ax.transAxes, fontsize=19, color="#18324b", fontweight="bold")

# Visual placeholders.
visuals = [
    (0.04, 0.43, 0.43, 0.27, "Average Engagement Rate by Content Type", "Clustered bar chart: content type vs average post ER"),
    (0.52, 0.43, 0.43, 0.27, "Engagement Trend by Date", "Line chart: date / month vs average post ER"),
    (0.04, 0.10, 0.43, 0.27, "Posting Time Heatmap", "Matrix: day name x posting hour; conditional formatting by average ER"),
    (0.52, 0.10, 0.43, 0.27, "Top 10 Posts", "Table: post ID, platform, type, views and engagement rate"),
]
for x, y, w, h, title, detail in visuals:
    ax = fig.add_axes([x, y, w, h])
    ax.set_facecolor("white")
    for spine in ax.spines.values(): spine.set_color("#d3dce4")
    ax.set_xticks([]); ax.set_yticks([])
    ax.text(0.03, 0.84, title, transform=ax.transAxes, fontsize=11, color="#18324b", fontweight="bold")
    ax.text(0.03, 0.52, detail, transform=ax.transAxes, fontsize=9, color="#52697d", wrap=True)
    ax.text(0.03, 0.12, "[Power BI visual placement area]", transform=ax.transAxes, fontsize=8, color="#8a98a5")
fig.savefig(PBI / "Dashboard_Layout_Wireframe.png", dpi=170, bbox_inches="tight")
plt.close(fig)
print("Created schema diagram and Power BI dashboard wireframe.")
