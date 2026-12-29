"""Build the PDF report from result.csv (run the analysis script first)."""
from pathlib import Path
import pandas as pd
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics.shapes import Drawing
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, KeepTogether

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "result.csv")
BLUE = colors.HexColor("#1f3a8a")
st = getSampleStyleSheet()
h = lambda t: Paragraph(t, st["Heading2"])
p = lambda t: Paragraph(t, st["BodyText"])

def table(rows):
    return Table(rows, repeatRows=1, style=[
        ("BACKGROUND", (0, 0), (-1, 0), BLUE), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"), ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#c7cfe3"))])

def chart(series):
    d, c = Drawing(460, 180), VerticalBarChart()
    c.x, c.y, c.width, c.height = 40, 25, 400, 140
    c.data = [list(series.values)]
    c.categoryAxis.categoryNames = [str(i) for i in series.index]
    c.valueAxis.valueMin = 0
    c.bars[0].fillColor = BLUE
    c.barLabels.nudge, c.barLabelFormat = 7, "%.0f"
    d.add(c)
    return d

totals = df.groupby("platform")["students"].sum().sort_values(ascending=False)
avg = df.groupby("type")["students"].mean()
paid = df[df["type"] == "Paid"]
best = paid.loc[paid["value_score"].idxmax()]
rows = [["Course", "Platform", "Students", "Rating", "Price (PKR)", "Type"]] + [
    [r.course, r.platform, f"{r.students:,}", "not given" if pd.isna(r.rating) else r.rating,
     f"{r.price_pkr:,}", r.type] for r in df.itertuples()]

story = [
    Paragraph("Online Course Enrollment Analysis", st["Title"]),
    h("1. Objective"),
    p("Clean a small course enrollment dataset with Python and pandas, then compare platforms, free and paid courses, and value for money."),
    h("2. Method"),
    p("Read courses.csv; remove commas and words from student counts; convert data types; keep a missing rating empty; "
      "add course type and value score (rating divided by price); group, filter and sort; save result.csv."),
    h("3. Cleaned data"), table(rows),
    h("4. Students by platform"), chart(totals),
    KeepTogether([h("5. Free and paid courses"), chart(avg)]),
    p(f"Free courses average {avg['Free']:,.0f} students and paid courses {avg['Paid']:,.0f}."),
    h("6. Findings"),
    p(f"Total enrollment is {df['students'].sum():,} students across {len(df)} courses."),
    p(f"{totals.index[0]} is the top platform with {totals.iloc[0]:,} students."),
    p(f"{best.course} has the highest rating per rupee among rated paid courses."),
    h("7. Limitations"),
    p("Six courses are too few to draw general conclusions. Professional Practice has no rating, so it is left out of the value comparison. "
      "Rating divided by price is a simple measure and ignores course length and content."),
]
SimpleDocTemplate(str(ROOT / "report" / "report.pdf"), title="Online Course Enrollment Analysis").build(story)
