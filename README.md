

# AI Engineer Journey

My 16-week path from Anaplan solution architect to applied AI engineer,
focused on FP&A and planning use cases.

## About me

Anaplan model builder and solution architect with experience in banking
and consulting. I am building on my planning and finance background to
create AI tools for FP&A teams.

## Progress

| Week | Topic | Status |
|------|-------|--------|
| 0 | Setup, Git, first variance analysis | Done |
| 1 | pandas, data cleaning, SQL basics, functions | Done |
| 2 | Advanced SQL, APIs | In progress |
| 3 | LLM basics and the Claude API | Planned |

## Projects

### Variance analysis (`week00-variance`)
Compares actuals to budget, flags unfavorable variances above 5%,
and creates a summary by month and region.

- Revenue: a positive variance is favorable
- Opex: a negative variance is favorable

## Folder structure

- `week00-variance/` – first project: variance analysis
- `week01-pandas/` – pandas practice: aggregation, merge, dates, cleaning
- `week01-sql/` – SQL practice with SQLite
- `practice/` – small experiments

## How to run

    python3 -m venv .venv
    source .venv/bin/activate
    pip install pandas numpy
    python week00-variance/variance.py

## Tools

Python, pandas, NumPy, SQL (SQLite), Git, GitHub, VS Code