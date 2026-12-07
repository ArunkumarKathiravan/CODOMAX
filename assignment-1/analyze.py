"""Analyze a CSV of student scores and save tables, charts, and a report."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Save charts without requiring a desktop display.
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SUBJECTS = ["Math", "Science", "English"]


def load_students(path):
    data = pd.read_csv(path)
    required = ["student_id", *SUBJECTS]
    missing = set(required) - set(data.columns)
    if missing:
        raise ValueError(f"Missing columns: {', '.join(sorted(missing))}")
    if data.empty:
        raise ValueError("The dataset has no students.")
    data = data[required].copy()
    if data.student_id.isna().any() or data.student_id.astype(str).str.strip().eq("").any():
        raise ValueError("Every student must have an ID.")
    data["student_id"] = data.student_id.astype(str).str.strip()
    if data.student_id.duplicated().any():
        raise ValueError("Student IDs must be unique.")
    for subject in SUBJECTS:
        scores = pd.to_numeric(data[subject], errors="raise")
        if (scores.notna() & (~np.isfinite(scores) | ~scores.between(0, 100))).any():
            raise ValueError(f"{subject} scores must be between 0 and 100.")
        data[subject] = scores
    return data


def analyze(data, output):
    output.mkdir(parents=True, exist_ok=True)
    scores = data[SUBJECTS]
    missing = scores.isna().sum()
    missing.rename("missing_count").to_csv(output / "missing_values.csv")
    result = data.copy()
    result["subjects_recorded"] = scores.notna().sum(axis=1)
    result["average"] = scores.mean(axis=1)
    # Grades require all subjects; missing scores are never replaced with zero.
    complete = result.subjects_recorded.eq(len(SUBJECTS))
    result["grade"] = np.select(
        [~complete, result.average.ge(90), result.average.ge(80),
         result.average.ge(70), result.average.ge(60), result.average.ge(50)],
        ["Incomplete", "A", "B", "C", "D", "E"], default="F")
    result.to_csv(output / "student_results.csv", index=False, float_format="%.2f")
    summary = scores.agg(["count", "mean", "median", "min", "max", "std"]).T
    summary.to_csv(output / "subject_summary.csv", float_format="%.2f")

    fig, ax = plt.subplots(figsize=(7, 4))
    summary["mean"].plot.bar(ax=ax, color=["#4477AA", "#228833", "#EEAA33"])
    ax.set(title="Mean recorded score by subject", ylabel="Score (0–100)", ylim=(0, 100))
    ax.tick_params(axis="x", rotation=0)
    fig.tight_layout()
    fig.savefig(output / "subject_averages.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4))
    result.grade.value_counts().reindex(["A", "B", "C", "D", "E", "F", "Incomplete"], fill_value=0).plot.bar(ax=ax, color="#4477AA")
    ax.set(title="Student grade distribution", ylabel="Students")
    ax.tick_params(axis="x", rotation=0)
    ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    fig.tight_layout()
    fig.savefig(output / "grade_distribution.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(result.loc[complete, "average"], bins=np.arange(0, 101, 10), color="#228833", edgecolor="white")
    ax.set(title="Average scores (complete records only)", xlabel="Average score", ylabel="Students", xlim=(0, 100))
    ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    fig.tight_layout()
    fig.savefig(output / "average_distribution.png", dpi=160)
    plt.close(fig)

    eligible = result.loc[complete]
    lines = ["STUDENT PERFORMANCE REPORT", f"Students: {len(result)}",
             f"Complete records: {len(eligible)}",
             f"Missing subject scores: {int(missing.sum())}",
             "Missing scores by subject: " + ", ".join(f"{s}: {missing[s]}" for s in SUBJECTS),
             "Averages use available scores. Grades require all three scores.",
             "Grade bands: A >=90, B >=80, C >=70, D >=60, E >=50, F <50.",
             "For this project, passing means an overall average >=50."]
    if not eligible.empty:
        lines += [f"Class average (complete records): {eligible.average.mean():.2f}",
                  f"Pass rate (complete records): {eligible.average.ge(50).mean():.1%}",
                  "Highest average student ID(s): " + ", ".join(eligible.loc[eligible.average.eq(eligible.average.max()), "student_id"]),
                  f"Students with average below 50: {int(eligible.average.lt(50).sum())}"]
    else:
        lines.append("No complete records; class average and pass rate unavailable.")
    if summary["mean"].notna().any():
        lines += [f"Highest mean subject: {summary['mean'].idxmax()}",
                  f"Lowest mean subject: {summary['mean'].idxmin()}"]
    lines += ["Review missing scores before drawing conclusions; subject means may use different students.",
              "Low scores suggest opportunities for support, not explanations of their causes."]
    report = "\n".join(lines) + "\n"
    (output / "report.txt").write_text(report, encoding="utf-8")
    print(report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/students.csv"))
    parser.add_argument("--output", type=Path, default=Path("output"))
    args = parser.parse_args()
    try:
        analyze(load_students(args.input), args.output)
    except (ValueError, OSError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
