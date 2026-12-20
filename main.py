"""Online Course Enrollment Analysis
Instructor: Adnan Bach
"""
import pandas as pd

# ------------------------------
# 1. Python basics
# ------------------------------
student_name = input("Enter your name: ").strip()

if not student_name:
    print("Name cannot be empty.")
else:
    print(f"Welcome, {student_name}!")
    print("Instructor: Adnan Bach")

course_topics = ["Python", "Software Engineering", "Data Mining", "AI",
                 "Statistics", "Professional Practice"]

course_details = {
    "project": "Online Course Enrollment",
    "total_courses": len(course_topics)
}

print("\nCourses in this project:")
for course in course_topics:
    print("-", course)

print("\nProject details:", course_details)

# Validate a sample mark (0 to 100)
mark_text = input("\nEnter a practice mark (0-100): ").strip()
try:
    mark = float(mark_text)
    if mark < 0 or mark > 100:
        print("Invalid mark. Enter a value from 0 to 100.")
    else:
        print("Valid mark:", mark)
except ValueError:
    print("Invalid input. Please enter a number.")

# ------------------------------
# 2. Read and inspect CSV data
# ------------------------------
df = pd.read_csv("courses.csv")

print("\nFirst five rows:")
print(df.head())

print("\nDataset information:")
df.info()

print("\nDescriptive statistics:")
print(df.describe(include="all"))

# ------------------------------
# 3. Clean the data
# ------------------------------
# Remove commas and text from student counts, then convert to integers.
df["students"] = (
    df["students"].astype(str)
    .str.replace(",", "", regex=False)
    .str.replace(" students", "", regex=False)
)
df["students"] = pd.to_numeric(df["students"], errors="coerce").fillna(0).astype(int)

# Convert rating and price to numeric types.
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
df["price_pkr"] = pd.to_numeric(df["price_pkr"], errors="coerce")

# Fill missing ratings with the average rating and missing prices with zero.
df["rating"] = df["rating"].fillna(df["rating"].mean())
df["price_pkr"] = df["price_pkr"].fillna(0)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

# ------------------------------
# 4. Filter and sort
# ------------------------------
free_courses = df[df["price_pkr"] == 0]
paid_courses = df[df["price_pkr"] > 0]

print("\nFree courses:")
print(free_courses[["course", "platform", "students", "rating"]])

print("\nCourses sorted by rating:")
print(df.sort_values(by="rating", ascending=False)[
    ["course", "rating", "students"]
])

# ------------------------------
# 5. Add calculated columns
# ------------------------------
df["course_type"] = df["price_pkr"].apply(
    lambda price: "Free" if price == 0 else "Paid"
)

# Adding 1 avoids division by zero for free courses.
df["value_score"] = df["rating"] / (df["price_pkr"] + 1)

best_value = df.sort_values(by="value_score", ascending=False).iloc[0]

# ------------------------------
# 6. Grouping and analysis
# ------------------------------
print("\nFree vs Paid enrollment:")
print(df.groupby("course_type")["students"].agg(["count", "sum", "mean"]))

print("\nPlatform enrollment:")
platform_totals = df.groupby("platform")["students"].sum().sort_values(
    ascending=False
)
print(platform_totals)

top_platform = platform_totals.idxmax()

print("\nBest-value course:")
print(best_value[["course", "rating", "price_pkr", "value_score"]])

print("\nTop platform:", top_platform)

# ------------------------------
# 7. Save cleaned results
# ------------------------------
df.to_csv("cleaned_courses.csv", index=False)
print("\nProject completed! Saved cleaned_courses.csv")
