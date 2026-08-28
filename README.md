# HR Attrition Analysis — Python EDA Portfolio Project

**Status:** Personal portfolio project · **Data:** 100% synthetic, generated locally · Not affiliated with or based on any employer's real data.

Exploratory data analysis of a synthetic HR dataset (1,470 employees) to
identify the strongest drivers of employee attrition, with KPI reporting
and charts built in pandas + matplotlib.

## Why this project

Classic HR/People-Analytics EDA project, structured the way I'd approach
a real attrition study: start with overall KPIs, break down by segment,
test the "obvious" hypotheses (overtime, pay, tenure, satisfaction)
against the data, and land on concrete recommendations.

## Dataset

Generated with `data/generate_data.py` — 1,470 synthetic employee records
(structure loosely inspired by the well-known IBM HR Analytics dataset,
but every row is fabricated). Attrition is modeled probabilistically from
realistic drivers (overtime, satisfaction scores, tenure, pay, travel
frequency) so the EDA below surfaces genuine, sensible signal rather than
random noise.

Fields include: department, job role, age, tenure, monthly income,
job/environment satisfaction, work-life balance, overtime status, business
travel frequency, and attrition (Yes/No).

## Tech stack

Python, pandas, matplotlib, Jupyter (via nbformat/nbclient for
reproducible, pre-executed notebook output).

## Files

```
data/
  generate_data.py                 # synthetic data generator
  hr_data.csv                      # 1,470 employee records
notebooks/
  attrition_analysis.py            # standalone script version (same analysis)
  hr_attrition_analysis.ipynb      # notebook version, pre-executed with real output
charts/
  01_overall_attrition.png
  02_attrition_by_department.png
  03_attrition_by_overtime.png
  04_attrition_by_tenure.png
  05_income_distribution.png
  06_worklife_balance.png
output/
  kpi_summary.txt                  # verified KPI output
  attrition_by_segment.csv         # role/department breakdown
```

## Reproduce it yourself

```bash
pip install pandas matplotlib faker
python3 data/generate_data.py           # regenerate synthetic data (optional)
python3 notebooks/attrition_analysis.py # runs full EDA, saves charts + output
```

Or open `notebooks/hr_attrition_analysis.ipynb` in Jupyter — it's already
been executed once so the charts and tables render immediately even
without re-running it, but you can re-run all cells to verify it's live.

## Key KPIs (real, verified output — see `output/kpi_summary.txt`)

| Metric | Value |
|---|---|
| Total employees | 1,470 |
| Employees who left | 290 |
| Overall attrition rate | **19.7%** |
| Avg tenure | 4.12 years |
| Avg monthly income | $6,533 |

**Attrition rate by overtime status:**

| Overtime | Attrition Rate |
|---|---|
| Yes | 26.7% |
| No | 16.8% |

**Attrition rate by department:**

| Department | Attrition Rate |
|---|---|
| IT | 22.3% |
| HR | 20.3% |
| Sales | 19.6% |
| Finance | 19.5% |
| R&D | 18.5% |

**Attrition rate by tenure:**

| Tenure | Attrition Rate |
|---|---|
| 0–1 yrs | 23.8% |
| 2–3 yrs | 18.8% |
| 4–7 yrs | 17.0% |
| 8–15 yrs | 16.0% |
| 16+ yrs | 18.9% |

## Key findings

- **Overtime is the single strongest driver** — employees working overtime leave at ~1.6x the rate of those who don't.
- **First-year attrition is the highest of any tenure band** — a classic early-engagement/onboarding risk window.
- **Work-life balance and job satisfaction are inversely correlated with attrition**, as expected, and compound with overtime.
- **IT has the highest departmental attrition rate**, led by Software Engineer and IT Support roles.

## Recommendations

1. Investigate overtime load in IT and Sales Manager roles specifically — the segments combining high overtime exposure with high attrition (see `output/attrition_by_segment.csv`).
2. Strengthen new-hire onboarding and 90-day check-ins to address the year-one attrition spike.
3. Review compensation for roles in the lower income percentiles, where attrition risk is visibly elevated.

## What I'd add next

- A simple logistic regression / decision tree to rank feature importance formally, rather than univariate breakdowns
- Cost-of-attrition estimate (recruiting + onboarding cost × leavers) to quantify business impact
- An interactive dashboard (Tableau/Power BI) version of the same KPIs
