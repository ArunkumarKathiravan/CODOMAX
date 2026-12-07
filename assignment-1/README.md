# Student Performance Data Analysis

A beginner Python project for Module 01, Week 1. It uses Pandas for CSV analysis, NumPy for grade classification and histogram bins, and Matplotlib for three charts.

**Live HTML report:** https://arunkumarkathiravan.github.io/CODOMAX/assignment-1/report.html

## Run locally

Use Python 3.10 or newer. From this project folder:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python analyze.py
```

On macOS/Linux, use `.venv/bin/python` instead of `.venv\Scripts\python`.

To analyze another CSV:

```powershell
.venv\Scripts\python analyze.py --input data/students.csv --output output
```

## Dataset and assumptions

The included 20-student dataset is synthetic, with three deliberately missing scores. It contains no real student information. CSV columns must be `student_id,Math,Science,English`; scores must be numeric, from 0 to 100. Blank scores are allowed. IDs must be present and unique. Extra columns are ignored.

Student averages use the available subjects. A record missing any score receives `Incomplete` instead of a grade and is excluded from the class average, pass rate, and average-score histogram. Subject statistics use available scores without imputation. Standard deviation is the sample standard deviation. Calculations use unrounded values; exported numbers have two decimal places.

| Grade | Average |
| --- | --- |
| A | 90–100 |
| B | 80 to below 90 |
| C | 70 to below 80 |
| D | 60 to below 70 |
| E | 50 to below 60 |
| F | Below 50 |

Passing is defined here as an overall average of at least 50, not a minimum in every subject. These are project assumptions, not institutional grading rules.

## Outputs

The `output` folder contains student results, subject statistics, missing-value counts, a text findings report, and PNG charts of subject means, grade counts, and complete-record average scores. Running again replaces files with the same names in the selected output folder.

Open `report.html` in a browser for a formatted report with findings, a summary table, and the three charts. Keep the `output` folder beside the HTML file so its chart images load.

Review `output/report.txt` for calculated findings. Missing scores can affect subject comparisons, and this small synthetic dataset cannot establish why students perform differently.

## Submission

1. Run the project and review the generated tables and charts.
2. Create a GitHub repository and upload this project, including the sample outputs. Use only synthetic or appropriately anonymized data.
3. Add the repository URL to the LinkedIn draft below and publish after adapting it to reflect your own work and understanding.
4. Submit the GitHub repository URL and LinkedIn post URL on your internship dashboard.

### LinkedIn draft

I completed a Student Performance Data Analysis project for Week 1 of my internship learning module. Using Python, NumPy, Pandas, and Matplotlib, I analyzed a synthetic CSV dataset, calculated student averages and grades, identified missing values, and created charts to summarize performance.

One key learning: missing scores should be handled explicitly. This project reports incomplete records separately instead of treating missing values as zero.

Repository: [insert your GitHub repository URL]

#Python #DataAnalysis #Pandas #NumPy #Matplotlib #LearningByDoing
