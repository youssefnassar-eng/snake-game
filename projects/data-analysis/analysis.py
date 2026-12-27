"""Reproducible EDA demo using synthetic student-score records."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

OUT = Path(__file__).parent / "outputs"
OUT.mkdir(exist_ok=True)

def build_sample(seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    n = 120
    study_hours = rng.uniform(0.5, 8.0, n).round(1)
    attendance = rng.uniform(55, 100, n).round(1)
    noise = rng.normal(0, 9, n)
    scores = np.clip(38 + 5.2 * study_hours + 0.22 * (attendance - 75) + noise, 0, 100)
    df = pd.DataFrame({
        "student_id": np.arange(1, n + 1),
        "study_hours": study_hours,
        "attendance_pct": attendance,
        "score": scores.round(1),
    })
    # Demonstrate a realistic missing-value cleaning step.
    df.loc[[7, 31, 88], "attendance_pct"] = np.nan
    return df

def main() -> None:
    df = build_sample()
    print("\n--- Preview ---\n", df.head())
    print("\n--- Missing values before cleaning ---\n", df.isna().sum())
    df["attendance_pct"] = df["attendance_pct"].fillna(df["attendance_pct"].median())
    df["result"] = pd.cut(df["score"], bins=[-1, 49, 69, 84, 100],
                          labels=["Needs support", "Pass", "Good", "Excellent"])
    print("\n--- Descriptive statistics ---\n", df.describe().round(2))
    print("\n--- Average score by result band ---\n", df.groupby("result", observed=True)["score"].mean().round(2))
    print("\nCorrelation matrix:\n", df[["study_hours", "attendance_pct", "score"]].corr().round(2))
    df.to_csv(OUT / "student_scores.csv", index=False)

    plt.figure(figsize=(8, 5))
    plt.scatter(df["study_hours"], df["score"], alpha=0.7)
    plt.xlabel("Study hours per day")
    plt.ylabel("Score")
    plt.title("Study time vs. score (synthetic sample)")
    plt.tight_layout()
    plt.savefig(OUT / "study_hours_vs_score.png", dpi=150)
    plt.close()

    df.groupby("result", observed=True)["score"].mean().plot(kind="bar", rot=0)
    plt.ylabel("Average score")
    plt.title("Average score by result band")
    plt.tight_layout()
    plt.savefig(OUT / "average_score_by_band.png", dpi=150)
    plt.close()
    print(f"\nSaved dataset and charts in: {OUT}")

if __name__ == "__main__":
    main()
