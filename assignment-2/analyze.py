"""Clean and explore the Palmer Penguins dataset."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "penguins.csv"
OUT = ROOT / "output"
NUMERIC = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]


def main():
    OUT.mkdir(exist_ok=True)
    raw = pd.read_csv(DATA)
    required = {"species", "island", "sex", "year", *NUMERIC}
    if not required.issubset(raw.columns):
        raise ValueError(f"Missing columns: {sorted(required - set(raw.columns))}")
    before = len(raw)
    duplicates = int(raw.duplicated().sum())
    missing_before = raw.isna().sum()
    clean = raw.drop_duplicates().copy()
    for col in NUMERIC:
        clean[col] = pd.to_numeric(clean[col], errors="coerce")
        clean.loc[~clean[col].between(0, np.inf), col] = np.nan
    clean["sex"] = clean["sex"].astype("string").str.lower().str.strip()
    clean.loc[~clean["sex"].isin(["male", "female"]), "sex"] = pd.NA
    # Keep missing sex as Unknown; drop rows lacking physical measurements.
    clean["sex"] = clean["sex"].fillna("Unknown")
    clean = clean.dropna(subset=NUMERIC)
    clean.to_csv(OUT / "penguins_clean.csv", index=False)
    quality = pd.DataFrame({"missing_in_raw": missing_before, "missing_after_cleaning": clean.isna().sum()})
    quality.to_csv(OUT / "data_quality.csv")

    by_species = clean.groupby("species")[NUMERIC].agg(["count", "mean", "median"])
    by_species.to_csv(OUT / "species_summary.csv", float_format="%.2f")
    by_island = clean.groupby(["island", "species"]).agg(penguins=("species", "size"), mean_mass_g=("body_mass_g", "mean"))
    by_island.to_csv(OUT / "island_species_summary.csv", float_format="%.2f")
    # Filter and sort a concrete subset for inspection.
    clean.loc[clean.body_mass_g >= 5000].sort_values("body_mass_g", ascending=False).to_csv(
        OUT / "heavy_penguins.csv", index=False)
    correlation = clean[NUMERIC].corr()
    correlation.to_csv(OUT / "correlations.csv", float_format="%.3f")

    ax = clean.groupby("species").body_mass_g.mean().sort_values().plot.bar(color="#287c8e", figsize=(7, 4))
    ax.set(title="Mean body mass by species", xlabel="Species", ylabel="Body mass (g)")
    ax.tick_params(axis="x", rotation=0)
    ax.figure.tight_layout()
    ax.figure.savefig(OUT / "mean_mass_by_species.png", dpi=160)
    plt.close(ax.figure)

    fig, ax = plt.subplots(figsize=(7, 5))
    for species, group in clean.groupby("species"):
        ax.scatter(group.flipper_length_mm, group.body_mass_g, label=species, alpha=.7)
    ax.set(title="Flipper length and body mass", xlabel="Flipper length (mm)", ylabel="Body mass (g)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUT / "flipper_vs_mass.png", dpi=160)
    plt.close(fig)

    counts = clean.groupby(["island", "species"]).size().unstack(fill_value=0)
    ax = counts.plot.bar(stacked=True, figsize=(7, 4))
    ax.set(title="Observed penguins by island and species", xlabel="Island", ylabel="Penguins")
    ax.tick_params(axis="x", rotation=0)
    ax.figure.tight_layout()
    ax.figure.savefig(OUT / "species_by_island.png", dpi=160)
    plt.close(ax.figure)

    corr = correlation.loc["flipper_length_mm", "body_mass_g"]
    species_means = clean.groupby("species").body_mass_g.mean().sort_values(ascending=False)
    lines = ["PALMER PENGUINS DATA ANALYSIS", f"Raw records: {before}",
             f"Exact duplicate rows removed: {duplicates}", f"Clean records: {len(clean)}",
             f"Rows removed for missing measurements: {before - duplicates - len(clean)}",
             f"Missing sex in raw data: {int(missing_before['sex'])}; labeled Unknown in clean data.",
             "Mean body mass by species (g): " + ", ".join(f"{k} {v:.1f}" for k, v in species_means.items()),
             f"Flipper length / body mass Pearson correlation: {corr:.3f}",
             f"Penguins with body mass >= 5000 g: {int(clean.body_mass_g.ge(5000).sum())}",
             "Species are not evenly distributed across islands in this sample.",
             "Correlation and group differences are descriptive; they do not prove causation.",
             "Missing measurements and sampling differences limit generalization."]
    report = "\n".join(lines) + "\n"
    (OUT / "summary.txt").write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
