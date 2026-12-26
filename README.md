<div align="center">

# Online Course Enrollment Analysis

**A Python and Pandas project that cleans and analyses enrollment data for six online courses.**

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-charts-11557c)
![License](https://img.shields.io/badge/Made%20for-learning-2a9d8f)

</div>

| | |

Project Information
Detail
Information
Project Title
Online Course Enrollment Analysis
Author
Farhat Ullah
Roll Number
48
Department
Data Science
Semester
5th
University
University of Malakand
Instructor
Mr. Adnan Bacha
Programming Language
Python
Libraries
Pandas
## Overview

The project reads a small course dataset, fixes messy values, adds calculated columns, answers a few business questions and saves a cleaned file. It is meant to show the core Pandas workflow from start to finish.

## Key findings

- **Coursera** has the most students (2,700), ahead of Udemy (1,700), Khan Academy (1,100) and edX (700).
- **Free courses attract more students**: 3,800 enrolled in free courses against 2,400 in paid ones (about 61% to 39%).
- **AI** is the highest rated course (4.9) and also the best value, since it is free.
- **Statistics** has the lowest rating (4.5).

## Charts

<table>
<tr>
<td><img src="docs/rating_by_course.png" alt="Courses ranked by rating"></td>
<td><img src="docs/enrollment_by_platform.png" alt="Enrollment by platform"></td>
</tr>
<tr>
<td><img src="docs/free_vs_paid.png" alt="Free vs paid enrollment"></td>
<td><img src="docs/price_vs_students.png" alt="Price versus enrollment"></td>
</tr>
</table>

## Sample output

The full console output of a run is saved in [`docs/sample_output.txt`](docs/sample_output.txt). A short extract:

```text
Free vs Paid enrollment:
             count   sum         mean
course_type
Free             3  3800  1266.666667
Paid             3  2400   800.000000

Platform enrollment:
Coursera        2700
Udemy           1700
Khan Academy    1100
edX              700

Best-value course: AI (rating 4.9, price 0 PKR)
Top platform: Coursera
```

## Courses

Python · Software Engineering · Data Mining · AI · Statistics · Professional Practice

## Dataset

Columns: `course`, `platform`, `students`, `rating`, `price_pkr`.

| File | Purpose |
|---|---|
| `courses.csv` | Raw data. It deliberately contains a missing rating and text-formatted student counts (`1,200`, `900 students`) so the cleaning step has real work to do. |
| `courses_clean.csv` | A tidy copy of the same data with no missing values. |
| `cleaned_courses.csv` | Output written by `main.py`, with the added `course_type` and `value_score` columns. |

The one missing rating (Professional Practice) is filled with the average of the other ratings, 4.7.

## What the program does

1. Asks for your name and a practice mark, and validates the mark (0 to 100).
2. Loads the CSV and shows `head()`, `info()` and `describe()`.
3. Cleans it: removes commas and text from student counts, converts types, fills missing values.
4. Filters free and paid courses and sorts by rating.
5. Adds `course_type` (Free or Paid) and `value_score = rating / (price_pkr + 1)`. The `+1` avoids dividing by zero for free courses.
6. Groups by course type and by platform, and finds the best-value course and the top platform.
7. Saves `cleaned_courses.csv`.

## Pandas concepts demonstrated

`read_csv()` · `head()` · `info()` · `describe()` · missing-value handling · type conversion · boolean filtering · `sort_values()` · `groupby()` with `agg()` · calculated columns with `apply()` · `to_csv()`

## Getting started

```bash
git clone https://github.com/farhatullah119/Online-Course-Enrollment.git
cd Online-Course-Enrollment
pip install -r requirements.txt
python main.py            # analysis, writes cleaned_courses.csv
python make_charts.py     # rebuilds the images in docs/
```

## Project structure

```
main.py                 analysis script
make_charts.py          creates the chart images
courses.csv             raw dataset
courses_clean.csv       tidy copy of the dataset
cleaned_courses.csv     output of main.py
docs/                   charts and sample console output
requirements.txt
```

## Author

**Farhat Ullah** ([@farhatullah119](https://github.com/farhatullah119)), under the guidance of instructor **Adnan Bach**.
