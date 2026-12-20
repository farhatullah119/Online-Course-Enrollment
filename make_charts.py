"""Create the chart images used in the README (saved in docs/).

Run after main.py:  python make_charts.py
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

OUT = "docs"
os.makedirs(OUT, exist_ok=True)

df = pd.read_csv("cleaned_courses.csv")

NAVY, TEAL, ORANGE, GREY = "#1f3a5f", "#2a9d8f", "#e9a23b", "#6b7280"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": GREY, "axes.titleweight": "bold", "axes.titlesize": 13})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=160, facecolor="white")
    plt.close(fig)


# 1. Courses ranked by rating
d = df.sort_values("rating")
fig, ax = plt.subplots(figsize=(8, 4.5))
bars = ax.barh(d["course"], d["rating"], color=TEAL)
ax.set_xlim(4.0, 5.0)
ax.set_xlabel("Rating (out of 5)")
ax.set_title("Courses ranked by rating")
ax.bar_label(bars, fmt="%.1f", padding=4)
save(fig, "rating_by_course.png")

# 2. Enrollment per platform
p = df.groupby("platform")["students"].sum().sort_values()
fig, ax = plt.subplots(figsize=(8, 4.5))
bars = ax.barh(p.index, p.values, color=NAVY)
ax.set_xlabel("Total students")
ax.set_title("Enrollment by platform")
ax.bar_label(bars, padding=4)
ax.set_xlim(0, p.max() * 1.12)
save(fig, "enrollment_by_platform.png")

# 3. Free vs paid enrollment
t = df.groupby("course_type")["students"].sum()
fig, ax = plt.subplots(figsize=(5.5, 5))
ax.pie(t.values, labels=t.index, autopct=lambda v: f"{v:.0f}%", startangle=90,
       colors=[ORANGE if k == "Paid" else TEAL for k in t.index],
       wedgeprops={"width": 0.45, "edgecolor": "white"})
ax.set_title("Free vs paid enrollment")
save(fig, "free_vs_paid.png")

# 4. Price vs students
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.scatter(df["price_pkr"], df["students"], s=df["rating"] ** 4 / 2, color=ORANGE, alpha=.85,
           edgecolor="white")
for _, r in df.iterrows():
    ax.annotate(r["course"], (r["price_pkr"], r["students"]), textcoords="offset points",
                xytext=(8, 6), fontsize=9)
ax.set_xlabel("Price (PKR)")
ax.set_ylabel("Students")
ax.set_title("Price vs enrollment (bubble size = rating)")
ax.margins(x=.15, y=.15)
save(fig, "price_vs_students.png")
print("Charts saved in", OUT)
