"""
attrition_analysis.py

Exploratory data analysis and KPI reporting on the synthetic HR
attrition dataset. Produces:
  - console KPI summary (output/kpi_summary.txt)
  - a set of charts saved to charts/
  - a segment-level attrition breakdown (output/attrition_by_segment.csv)

Run with:
    python3 notebooks/attrition_analysis.py
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

pd.set_option("display.width", 120)

DATA_PATH = "data/hr_data.csv"
CHART_DIR = "charts"
OUTPUT_DIR = "output"

os.makedirs(CHART_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.edgecolor": "#333333",
    "axes.grid": True,
    "grid.color": "#e0e0e0",
    "grid.linewidth": 0.6,
    "font.size": 10,
})

COLOR_STAY = "#3b7dd8"
COLOR_LEAVE = "#d84b3b"


def load_data():
    df = pd.read_csv(DATA_PATH)
    return df


def kpi_summary(df):
    lines = []
    total = len(df)
    leavers = (df.attrition == "Yes").sum()
    rate = leavers / total

    lines.append("=" * 60)
    lines.append("HR ATTRITION - KPI SUMMARY")
    lines.append("=" * 60)
    lines.append(f"Total employees:            {total}")
    lines.append(f"Employees who left:         {leavers}")
    lines.append(f"Overall attrition rate:     {rate:.1%}")
    lines.append(f"Avg tenure (years):         {df.years_at_company.mean():.2f}")
    lines.append(f"Avg monthly income:         ${df.monthly_income.mean():,.0f}")
    lines.append("")

    lines.append("Attrition rate by OVERTIME status:")
    ot = df.groupby("overtime").attrition.apply(lambda s: (s == "Yes").mean())
    for k, v in ot.items():
        lines.append(f"  {k:>5}: {v:.1%}")
    lines.append("")

    lines.append("Attrition rate by DEPARTMENT:")
    dep = df.groupby("department").attrition.apply(lambda s: (s == "Yes").mean()).sort_values(ascending=False)
    for k, v in dep.items():
        lines.append(f"  {k:<10}: {v:.1%}")
    lines.append("")

    lines.append("Attrition rate by WORK-LIFE BALANCE score (1=worst, 4=best):")
    wlb = df.groupby("work_life_balance").attrition.apply(lambda s: (s == "Yes").mean())
    for k, v in wlb.items():
        lines.append(f"  Score {k}: {v:.1%}")
    lines.append("")

    lines.append("Attrition rate by TENURE bucket:")
    df["tenure_bucket"] = pd.cut(
        df.years_at_company, bins=[-1, 1, 3, 7, 15, 100],
        labels=["0-1 yrs", "2-3 yrs", "4-7 yrs", "8-15 yrs", "16+ yrs"]
    )
    ten = df.groupby("tenure_bucket", observed=True).attrition.apply(lambda s: (s == "Yes").mean())
    for k, v in ten.items():
        lines.append(f"  {k:<10}: {v:.1%}")

    text = "\n".join(lines)
    print(text)
    with open(f"{OUTPUT_DIR}/kpi_summary.txt", "w") as f:
        f.write(text + "\n")
    return df


def segment_breakdown(df):
    seg = (
        df.groupby(["department", "job_role"])
        .agg(
            headcount=("employee_id", "count"),
            attrition_rate=("attrition", lambda s: round((s == "Yes").mean(), 3)),
            avg_income=("monthly_income", lambda s: round(s.mean(), 0)),
            avg_tenure=("years_at_company", lambda s: round(s.mean(), 1)),
        )
        .sort_values("attrition_rate", ascending=False)
    )
    seg.to_csv(f"{OUTPUT_DIR}/attrition_by_segment.csv")
    print("\nTop 5 highest-attrition role/department segments:")
    print(seg.head(5).to_string())
    return seg


def make_charts(df):
    # 1. Overall attrition rate (donut-style bar)
    fig, ax = plt.subplots(figsize=(5, 4))
    counts = df.attrition.value_counts()
    ax.bar(counts.index, counts.values, color=[COLOR_STAY, COLOR_LEAVE])
    ax.set_title("Employee Attrition — Overall Counts")
    ax.set_ylabel("Employees")
    for i, v in enumerate(counts.values):
        ax.text(i, v + 10, str(v), ha="center", fontweight="bold")
    fig.tight_layout()
    fig.savefig(f"{CHART_DIR}/01_overall_attrition.png", dpi=150)
    plt.close(fig)

    # 2. Attrition rate by department
    fig, ax = plt.subplots(figsize=(7, 4))
    dep_rate = df.groupby("department").attrition.apply(lambda s: (s == "Yes").mean()).sort_values(ascending=False)
    ax.bar(dep_rate.index, dep_rate.values * 100, color=COLOR_LEAVE)
    ax.set_title("Attrition Rate by Department")
    ax.set_ylabel("Attrition rate (%)")
    ax.set_xticks(range(len(dep_rate.index)))
    ax.set_xticklabels(dep_rate.index, rotation=20, ha="right")
    fig.tight_layout()
    fig.savefig(f"{CHART_DIR}/02_attrition_by_department.png", dpi=150)
    plt.close(fig)

    # 3. Attrition by overtime
    fig, ax = plt.subplots(figsize=(5, 4))
    ot_rate = df.groupby("overtime").attrition.apply(lambda s: (s == "Yes").mean()).sort_values(ascending=False)
    ax.bar(ot_rate.index, ot_rate.values * 100, color=[COLOR_LEAVE, COLOR_STAY])
    ax.set_title("Attrition Rate: Overtime vs. No Overtime")
    ax.set_ylabel("Attrition rate (%)")
    fig.tight_layout()
    fig.savefig(f"{CHART_DIR}/03_attrition_by_overtime.png", dpi=150)
    plt.close(fig)

    # 4. Attrition by tenure bucket
    fig, ax = plt.subplots(figsize=(6, 4))
    ten_rate = df.groupby("tenure_bucket", observed=True).attrition.apply(lambda s: (s == "Yes").mean())
    ax.plot(ten_rate.index.astype(str), ten_rate.values * 100, marker="o", color=COLOR_LEAVE, linewidth=2)
    ax.set_title("Attrition Rate by Tenure")
    ax.set_ylabel("Attrition rate (%)")
    ax.set_xlabel("Years at company")
    fig.tight_layout()
    fig.savefig(f"{CHART_DIR}/04_attrition_by_tenure.png", dpi=150)
    plt.close(fig)

    # 5. Income distribution: stayed vs. left
    fig, ax = plt.subplots(figsize=(6, 4))
    stayed = df[df.attrition == "No"].monthly_income
    left = df[df.attrition == "Yes"].monthly_income
    ax.hist(stayed, bins=25, alpha=0.6, label="Stayed", color=COLOR_STAY)
    ax.hist(left, bins=25, alpha=0.6, label="Left", color=COLOR_LEAVE)
    ax.set_title("Monthly Income Distribution: Stayed vs. Left")
    ax.set_xlabel("Monthly income ($)")
    ax.set_ylabel("Employees")
    ax.legend()
    fig.tight_layout()
    fig.savefig(f"{CHART_DIR}/05_income_distribution.png", dpi=150)
    plt.close(fig)

    # 6. Work-life balance vs attrition
    fig, ax = plt.subplots(figsize=(6, 4))
    wlb_rate = df.groupby("work_life_balance").attrition.apply(lambda s: (s == "Yes").mean())
    ax.bar(wlb_rate.index.astype(str), wlb_rate.values * 100, color=COLOR_LEAVE)
    ax.set_title("Attrition Rate by Work-Life Balance Score")
    ax.set_xlabel("Work-life balance score (1=worst, 4=best)")
    ax.set_ylabel("Attrition rate (%)")
    fig.tight_layout()
    fig.savefig(f"{CHART_DIR}/06_worklife_balance.png", dpi=150)
    plt.close(fig)

    print(f"\nSaved 6 charts to {CHART_DIR}/")


def main():
    df = load_data()
    df = kpi_summary(df)
    segment_breakdown(df)
    make_charts(df)


if __name__ == "__main__":
    main()
