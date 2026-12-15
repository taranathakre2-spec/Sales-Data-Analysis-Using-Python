from pathlib import Path
import pandas as pd

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle,
    PageBreak
)

# ---------------- PROJECT PATHS ----------------

ROOT = Path(__file__).resolve().parents[1]

DATA_FILE = ROOT / "outputs" / "cleaned_sales_data.csv"
CHARTS = ROOT / "outputs" / "charts"

PDF_FILE = ROOT / "reports" / "Sales_Data_Analysis_Report_Final.pdf"

PDF_FILE.parent.mkdir(exist_ok=True, parents=True)

# ---------------- LOAD DATA ----------------

if not DATA_FILE.exists():
    raise FileNotFoundError(
        "Cleaned dataset not found. First run: "
        "python src/sales_analysis.py"
    )

data = pd.read_csv(DATA_FILE)

data["Order Date"] = pd.to_datetime(
    data["Order Date"], errors="coerce"
)

data["Total Revenue"] = pd.to_numeric(
    data["Total Revenue"], errors="coerce"
)

# ---------------- KPI CALCULATION ----------------

total_revenue = data["Total Revenue"].sum()
total_orders = data["Order ID"].nunique()
total_units = data["Quantity"].sum()

average_order = (
    total_revenue / total_orders if total_orders else 0
)

top_product = (
    data.groupby("Product")["Total Revenue"]
    .sum().idxmax()
)

top_category = (
    data.groupby("Category")["Total Revenue"]
    .sum().idxmax()
)

top_region = (
    data.groupby("Region")["Total Revenue"]
    .sum().idxmax()
)

top_payment = data["Payment Method"].value_counts().idxmax()

# ---------------- PDF DOCUMENT ----------------

doc = SimpleDocTemplate(
    str(PDF_FILE),
    pagesize=A4,
    rightMargin=45,
    leftMargin=45,
    topMargin=45,
    bottomMargin=45
)

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="MainTitle",
    parent=styles["Title"],
    fontSize=22,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#17365D"),
    spaceAfter=15
))

styles.add(ParagraphStyle(
    name="SectionHeading",
    parent=styles["Heading2"],
    fontSize=15,
    textColor=colors.HexColor("#17365D"),
    spaceBefore=15,
    spaceAfter=8
))

styles.add(ParagraphStyle(
    name="BodyTextCustom",
    parent=styles["BodyText"],
    fontSize=9,
    leading=14,
    spaceAfter=7
))

story = []

# ---------------- COVER PAGE ----------------

story.append(Spacer(1, 65))

story.append(Paragraph(
    "SALES DATA ANALYSIS USING PYTHON",
    styles["MainTitle"]
))

story.append(Spacer(1, 25))

story.append(Paragraph(
    "PROJECT REPORT",
    ParagraphStyle(
        name="Subtitle",
        parent=styles["Heading2"],
        alignment=TA_CENTER,
        fontSize=17
    )
))

story.append(Spacer(1, 40))

story.append(Paragraph(
    "<b>Prepared By:</b> Tarana Thakre",
    styles["BodyTextCustom"]
))

story.append(Paragraph(
    "<b>Branch:</b> Computer Science Engineering (AI & ML)",
    styles["BodyTextCustom"]
))

story.append(Paragraph(
    "<b>Internship Organization:</b> AITECHGEN Technology",
    styles["BodyTextCustom"]
))

story.append(Spacer(1, 30))

story.append(Paragraph(
    "This project analyzes sales data using Python to "
    "identify revenue trends, product performance, "
    "customer behavior and business insights.",
    styles["BodyTextCustom"]
))

story.append(PageBreak())

# ---------------- INTRODUCTION ----------------

story.append(Paragraph(
    "1. Project Introduction",
    styles["SectionHeading"]
))

story.append(Paragraph(
    "Sales Data Analysis Using Python is a beginner-friendly "
    "data analytics project developed to analyze sales data "
    "and generate meaningful business insights. "
    "The project uses Python libraries for data cleaning, "
    "exploratory data analysis and visualization.",
    styles["BodyTextCustom"]
))

# ---------------- OBJECTIVES ----------------

story.append(Paragraph(
    "2. Project Objectives",
    styles["SectionHeading"]
))

objectives = [
    "Analyze overall sales performance.",
    "Identify top-performing products.",
    "Understand sales and revenue trends.",
    "Explore customer purchasing behavior.",
    "Perform data cleaning and preprocessing.",
    "Create meaningful data visualizations.",
    "Generate insights for business decisions."
]

for item in objectives:
    story.append(Paragraph(
        "• " + item,
        styles["BodyTextCustom"]
    ))

# ---------------- TECHNOLOGIES ----------------

story.append(Paragraph(
    "3. Technologies Used",
    styles["SectionHeading"]
))

technologies = [
    ["Technology", "Purpose"],
    ["Python", "Programming language"],
    ["Pandas", "Data manipulation"],
    ["NumPy", "Numerical operations"],
    ["Matplotlib", "Data visualization"],
    ["Seaborn", "Statistical visualization"],
    ["Jupyter Notebook", "Data analysis"],
    ["Excel", "Dataset inspection"]
]

tech_table = Table(technologies, colWidths=[180, 280])

tech_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0),
     colors.HexColor("#17365D")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("PADDING", (0, 0), (-1, -1), 7),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
]))

story.append(tech_table)

# ---------------- DATA CLEANING ----------------

story.append(Paragraph(
    "4. Data Cleaning and Preprocessing",
    styles["SectionHeading"]
))

story.append(Paragraph(
    "The dataset was inspected using Pandas. Duplicate records "
    "were removed, missing values were handled, date and "
    "numeric columns were converted into appropriate formats, "
    "and invalid quantity and unit price records were removed. "
    "Total Revenue was calculated using Quantity multiplied "
    "by Unit Price.",
    styles["BodyTextCustom"]
))

# ---------------- KPI TABLE ----------------

story.append(Paragraph(
    "5. Key Performance Indicators",
    styles["SectionHeading"]
))

kpis = [
    ["Metric", "Result"],
    ["Total Revenue", f"{total_revenue:,.2f}"],
    ["Total Orders", f"{total_orders:,}"],
    ["Units Sold", f"{total_units:,.0f}"],
    ["Average Order Value", f"{average_order:,.2f}"],
    ["Top Product", str(top_product)],
    ["Top Category", str(top_category)],
    ["Top Region", str(top_region)],
    ["Popular Payment Method", str(top_payment)]
]

kpi_table = Table(kpis, colWidths=[220, 240])

kpi_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0),
     colors.HexColor("#17365D")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("PADDING", (0, 0), (-1, -1), 7)
]))

story.append(kpi_table)

# ---------------- CHARTS ----------------

story.append(PageBreak())

story.append(Paragraph(
    "6. Data Visualization and Analysis",
    styles["SectionHeading"]
))

charts = [
    ("monthly_revenue.png", "Monthly Revenue Trend"),
    ("top_products.png", "Top 10 Products by Revenue"),
    ("category_share.png", "Category-wise Revenue Share"),
    ("region_revenue.png", "Region-wise Revenue"),
    ("payment_methods.png", "Orders by Payment Method")
]

for filename, title in charts:

    chart_path = CHARTS / filename

    if not chart_path.exists():
        raise FileNotFoundError(
            f"Chart not found: {chart_path}. "
            "First run python src/sales_analysis.py"
        )

    story.append(Paragraph(
        title,
        styles["SectionHeading"]
    ))

    img = Image(str(chart_path))
    img._restrictSize(450, 260)

    story.append(img)
    story.append(Spacer(1, 12))

# ---------------- BUSINESS INSIGHTS ----------------

story.append(PageBreak())

story.append(Paragraph(
    "7. Business Insights",
    styles["SectionHeading"]
))

insights = [
    f"{top_product} is the highest revenue-generating product.",
    f"{top_category} is the leading category by revenue.",
    f"{top_region} is the highest revenue-generating region.",
    f"{top_payment} is the most frequently used payment method."
]

for item in insights:
    story.append(Paragraph(
        "• " + item,
        styles["BodyTextCustom"]
    ))

# ---------------- RECOMMENDATIONS ----------------

story.append(Paragraph(
    "8. Business Recommendations",
    styles["SectionHeading"]
))

recommendations = [
    "Focus on products generating higher revenue.",
    "Analyze monthly revenue trends for better planning.",
    "Improve marketing strategies in lower-performing regions.",
    "Monitor customer purchasing patterns.",
    "Use data-driven decisions to improve business performance."
]

for item in recommendations:
    story.append(Paragraph(
        "• " + item,
        styles["BodyTextCustom"]
    ))

# ---------------- LIMITATIONS ----------------

story.append(Paragraph(
    "9. Project Limitations",
    styles["SectionHeading"]
))

story.append(Paragraph(
    "The analysis depends on the quality and completeness "
    "of the available dataset. The results represent the "
    "provided sales records and may not predict future "
    "business performance.",
    styles["BodyTextCustom"]
))

# ---------------- CONCLUSION ----------------

story.append(Paragraph(
    "10. Conclusion",
    styles["SectionHeading"]
))

story.append(Paragraph(
    "The Sales Data Analysis Using Python project successfully "
    "demonstrates how Python libraries can be used to clean, "
    "analyze and visualize sales data. The analysis identifies "
    "important revenue trends, top-performing products, "
    "category performance and regional sales patterns. "
    "The generated visualizations and business insights "
    "can support better understanding of sales performance "
    "and data-driven decision-making.",
    styles["BodyTextCustom"]
))

# ---------------- PAGE NUMBER ----------------

def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.drawCentredString(
        A4[0] / 2,
        25,
        f"Page {doc.page}"
    )
    canvas.restoreState()

# ---------------- GENERATE PDF ----------------

doc.build(
    story,
    onFirstPage=add_page_number,
    onLaterPages=add_page_number
)

print("\nPDF report generated successfully!")
print("Saved at:", PDF_FILE)