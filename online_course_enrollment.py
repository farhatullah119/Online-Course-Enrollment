import pandas as pd

# 1. Python basics and input validation
name = input("Enter your name: ").strip()

if not name:
    print("Name cannot be empty.")
else:
    print("Welcome,", name)

# Example list and dictionary
topics = ["Python", "Pandas", "Data Analysis"]
course_info = {"project": "Online Course Enrollment", "total_courses": 6}
print("Topics:", topics)
print("Project information:", course_info)

# 2. Read the CSV file
df = pd.read_csv("courses.csv")

print("\nFirst five rows:")
print(df.head())

print("\nDataset information:")
df.info()

print("\nDataset statistics:")
print(df.describe())

# 3. Clean missing values and fix data types
df["course"] = df["course"].fillna("Unknown")
df["platform"] = df["platform"].fillna("Unknown")

# Keep only digits and dots, so "1,200" and "900 students" are read correctly
df["students"] = df["students"].astype(str).str.replace(r"[^0-9.]", "", regex=True)
df["students"] = pd.to_numeric(df["students"], errors="coerce").fillna(0).astype(int)

# A missing rating stays empty: 0 would wrongly mark the course as the worst
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
df["price_pkr"] = pd.to_numeric(df["price_pkr"], errors="coerce").fillna(0).astype(int)

# 4. Filter paid courses
print("\nPaid courses:")
print(df[df["price_pkr"] > 0])

# 5. Sort courses by rating
print("\nCourses sorted by rating:")
print(df.sort_values("rating", ascending=False))

# 6. Group by platform and calculate total students
print("\nTotal students by platform:")
print(df.groupby("platform")["students"].sum())

# 7. Add calculated columns
df["type"] = df["price_pkr"].apply(lambda price: "Free" if price == 0 else "Paid")
df["value_score"] = df.apply(
    lambda row: round(row["rating"] / row["price_pkr"], 4)
    if row["price_pkr"] > 0 else 0.0,
    axis=1
)

# 8. Compare free and paid courses
print("\nAverage students: free vs paid")
print(df.groupby("type")["students"].mean())

# 9. Find the best-value paid course
paid_courses = df[df["price_pkr"] > 0]
if not paid_courses.empty:
    best_course = paid_courses.loc[paid_courses["value_score"].idxmax()]
    print("\nBest-value paid course:", best_course["course"])

# 10. Find the top platform by total students
top_platform = df.groupby("platform")["students"].sum().idxmax()
print("Top platform:", top_platform)

# 11. Save cleaned and analyzed data
df.to_csv("result.csv", index=False)
print("\nAnalysis completed. Result saved as result.csv")
