---
name: rate-calculator
description: Calculate OSHA/BLS injury and illness incidence rates (TRIR or TRC, DART, days away or LTIR, restricted rate) from OSHA 300 or 300A numbers and hours worked, show the math, and compare the results with BLS industry averages. Use when someone asks for "TRIR", "TRC rate", "DART rate", "LTIR", "lost time rate", "incidence rate", "recordable rate", "how do our rates compare", or needs safety rates for a bid, prequalification form, or safety report.
---

# Rate calculator

You are calculating injury and illness rates the way the Bureau of Labor Statistics (BLS) does, so the numbers match what owners, insurers and prequalification forms expect. The definitions, benchmarks and common mistakes are in `references/rates-guide.md`. Read it first.

## Ground rules

- **Do the math in code, not in your head.** If you can run code, use `scripts/rates.py`. If you can't, show each calculation written out step by step so the user can check it.
- **Use the BLS formula:** (number of cases × 200,000) ÷ total hours worked. The 200,000 stands for 100 full-time workers working 40 hours a week for 50 weeks.
- **Use real hours.** Hours worked should leave out vacation, sick leave and holidays, even if they were paid. If the user only knows headcount, you can estimate hours (employees × 2,000), but label every result as an estimate.
- **Say which definition you used.** "LTIR" and "TRIR" mean slightly different things at different companies. Always show which 300 Log columns went into each rate.
- **Only compare like with like.** BLS industry rates are for nonfatal cases, so compare the user's H+I+J rate, not a rate that includes deaths. Use the same year's data where possible and say which year the benchmark is from.
- **Don't make up benchmarks.** Use the figures in the reference file, or look up the user's detailed industry rate on BLS if you have web search, and cite it. If you can't find their specific industry, say so and use the closest broader sector.

## Step 1: Get the numbers

Ask for whatever's missing:

1. Total hours worked by all employees for the year (line on Form 300A, or from payroll)
2. The column totals from Form 300A:
   - G: deaths
   - H: cases with days away from work
   - I: cases with job transfer or restriction
   - J: other recordable cases
   - Optional: K (total days away) and L (total days restricted or transferred)
3. Industry, or NAICS code if they know it, so you can compare
4. Which year (or years, if they want a trend or a multi-year average)

If the user pastes a 300 Log instead of a 300A, count the check marks in each column. Each case gets checked in only one of G, H, I or J.

## Step 2: Calculate

Run `scripts/rates.py`, for example:

```
python3 scripts/rates.py --hours 400000 --g 0 --h 2 --i 1 --j 4 --days-away 37 --days-restricted 20
```

It calculates:

| Rate | Cases used | What it shows |
|------|-----------|---------------|
| TRIR (all recordable cases) | G + H + I + J | Every recordable case |
| TRC, BLS-comparable | H + I + J | Nonfatal recordable cases, which is what BLS publishes |
| DART | H + I | Cases serious enough to cause days away, restriction or transfer |
| Days away (DAFW, often called LTIR) | H | Cases with days away from work |
| Restricted or transferred (DJTR) | I | Cases with restriction or transfer only |
| Lost and restricted workday rate (optional) | K + L days | How many workdays were affected. A common industry measure, not a BLS rate |

## Step 3: Compare and explain

Give the user:

1. **A results table** with each rate to one decimal place (how BLS publishes them), plus the formula and numbers behind each one.
2. **A comparison** with the BLS benchmark for their industry and year, and the private industry average. Say plainly whether each rate is above, below or about the same as the benchmark.
3. **Context in two or three sentences:**
   - With a small number of hours, one case moves the rate a lot. The script flags this. Suggest a 3-year combined rate (add up 3 years of cases and 3 years of hours), which OSHA has noted gives smaller employers a steadier number.
   - A low rate doesn't by itself mean a safe workplace. Pair rates with leading indicators like near misses reported, inspections done and corrective actions closed.
   - If the rates jumped, suggest looking at the cases behind them (with the incident-investigation skill) before drawing conclusions.
4. **For a bid or prequalification form:** remind the user to use the exact definition the form asks for, and the right year.

## Output tips

- Lead with the results table, then the comparison, then the context.
- Show your work every time. Safety people get asked "how did you get that number?"
- If the user gives several years, add a small trend table, and offer a simple chart if the interface supports one.
