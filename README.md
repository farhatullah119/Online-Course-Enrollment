# Online Course Enrollment Analysis

A beginner-friendly Python and Pandas mini-project that analyzes six online courses.

## Courses
- Python
- Software Engineering
- Data Mining
- AI
- Statistics
- Professional Practice

## Dataset columns
`course`, `platform`, `students`, `rating`, `price_pkr`

`courses_clean.csv` is a tidy copy of the same data with no missing values.

The source `courses.csv` intentionally contains a missing rating and text-formatted student counts to demonstrate data cleaning.

## Requirements
- Python 3.9+
- pandas

Install Pandas:
```bash
python -m pip install pandas
```

## Run
Keep `main.py` and `courses.csv` in the same folder, then run:
```bash
python main.py
```

Enter your name and a practice mark when prompted.

## Pandas concepts demonstrated
- `read_csv()`, `head()`, `info()`, `describe()`
- Missing-value handling and data-type conversion
- Conditional filtering and `sort_values()`
- `groupby()` with aggregate functions
- Calculated columns: `course_type` and `value_score`
- Export with `to_csv()`

## Analysis
- Free vs paid student enrollment
- Course value score: `rating / (price_pkr + 1)` (the `+1` avoids division by zero)
- Platform with the highest total enrollment
- Courses ranked by rating

## Output
Running the program creates `cleaned_courses.csv` in the project folder.
