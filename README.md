# Online Course Enrollment

Cleaning and analysis of course enrollment data with Python and pandas, with a dashboard, a step-by-step live demo and a PDF report.

## Results

| Measure | Value |
|---|---|
| Total students | 6,200 |
| Top platform | Coursera (2,700) |
| Average students, free / paid | 1,267 / 800 |
| Best-value paid course | Software Engineering |

## Run

```bash
pip install -r requirements.txt
python online_course_enrollment.py
python report/make_report.py
```

## Dashboard and live demo

Open `docs/index.html` in a browser. To publish it with GitHub Pages: Settings, Pages, Deploy from a branch, `main`, `/docs`.

## Files

- `online_course_enrollment.py`: analysis script
- `courses.csv`: input data
- `result.csv`: cleaned output
- `docs/index.html`: dashboard and live demo
- `report/report.pdf`: report
