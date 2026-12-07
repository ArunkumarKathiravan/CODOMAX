# Assignment 2 — Real-World Dataset Analysis

**Live HTML report:** https://arunkumarkathiravan.github.io/CODOMAX/assignment-2/report.html

This project explores the [Palmer Penguins dataset](https://allisonhorst.github.io/palmerpenguins/), originally collected by Kristen Gorman and the Palmer Station LTER. The data is [CC0](https://github.com/allisonhorst/palmerpenguins) and includes penguin measurements from the Palmer Archipelago. The CSV is copied from the [official project repository](https://github.com/allisonhorst/palmerpenguins/blob/main/inst/extdata/penguins.csv) so this analysis runs offline.

## Run

From this folder, use Python 3.10 or newer:

```powershell
python -m pip install -r requirements.txt
python analyze.py
```

## What it does

- Imports the real CSV, checks required columns, audits missing values, and removes exact duplicate rows.
- Converts measurements to numbers, drops rows missing physical measurements, and labels missing sex as `Unknown` rather than guessing.
- Filters heavy penguins (at least 5000 g), sorts them by mass, and groups and aggregates measurements by species and island.
- Calculates a Pearson correlation between flipper length and body mass.
- Saves cleaned data, summary tables, a text analysis, and three charts in `output/`.

The data describes sampled penguins; relationships are not evidence of causation or a census of all penguins. The cleaning rules are documented in `analyze.py`.
