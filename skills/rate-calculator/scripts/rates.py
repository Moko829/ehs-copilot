#!/usr/bin/env python3
"""
EHS Copilot rate calculator.

Calculates OSHA/BLS-style injury and illness incidence rates from OSHA 300/300A
numbers, using the BLS formula: (number of cases x 200,000) / hours worked.

Usage examples:
  python3 rates.py --hours 400000 --h 2 --i 1 --j 4
  python3 rates.py --hours 130000 --g 0 --h 3 --i 2 --j 6 --days-away 45 --days-restricted 30
  python3 rates.py --employees 50 --h 1 --i 0 --j 2      (estimates hours, see the warning)

Column letters match the OSHA Form 300A summary:
  G = deaths, H = cases with days away from work,
  I = cases with job transfer or restriction, J = other recordable cases,
  K = total days away from work, L = total days of job transfer or restriction.
"""
import argparse
import json
import sys

BASE = 200_000  # 100 full-time workers x 40 hours/week x 50 weeks/year (BLS)


def rate(cases, hours):
    return cases * BASE / hours


def bls_round(x):
    # BLS publishes rates to one decimal place. Use round-half-up, not Python's
    # default round-half-to-even, so 1.25 shows as 1.3 the way most people expect.
    from decimal import Decimal, ROUND_HALF_UP
    return float(Decimal(str(x)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--hours", type=float, help="Total hours actually worked by all employees (Form 300A)")
    p.add_argument("--employees", type=float, help="Average number of employees, used only to ESTIMATE hours if --hours is missing")
    p.add_argument("--hours-per-employee", type=float, default=2000, help="Hours per employee for the estimate (default 2000)")
    p.add_argument("--g", type=int, default=0, help="Column G: deaths")
    p.add_argument("--h", type=int, default=0, help="Column H: cases with days away from work")
    p.add_argument("--i", type=int, default=0, help="Column I: cases with job transfer or restriction")
    p.add_argument("--j", type=int, default=0, help="Column J: other recordable cases")
    p.add_argument("--days-away", type=int, help="Column K: total days away from work")
    p.add_argument("--days-restricted", type=int, help="Column L: total days of job transfer or restriction")
    p.add_argument("--json", action="store_true", help="Print results as JSON")
    a = p.parse_args(argv)

    for name in ("g", "h", "i", "j"):
        if getattr(a, name) < 0:
            p.error(f"Column {name.upper()} can't be negative")

    warnings = []
    if a.hours is not None:
        hours = a.hours
        hours_source = "actual (from Form 300A or payroll)"
    elif a.employees is not None:
        hours = a.employees * a.hours_per_employee
        hours_source = f"ESTIMATED: {a.employees:g} employees x {a.hours_per_employee:g} hours"
        warnings.append("Hours were estimated. BLS says to use hours actually worked, leaving out vacation, "
                        "sick leave and holidays. Use real hours from payroll or Form 300A when you can.")
    else:
        p.error("Give --hours (preferred) or --employees")

    if hours <= 0:
        p.error("Hours worked must be more than zero")

    total_all = a.g + a.h + a.i + a.j
    total_nonfatal = a.h + a.i + a.j
    dart = a.h + a.i

    results = {
        "hours_worked": hours,
        "hours_source": hours_source,
        "cases": {"G_deaths": a.g, "H_days_away": a.h, "I_transfer_restriction": a.i, "J_other": a.j},
        "rates": {
            "TRIR (all recordable cases, G+H+I+J)": rate(total_all, hours),
            "TRC, BLS-comparable (nonfatal, H+I+J)": rate(total_nonfatal, hours),
            "DART (H+I)": rate(dart, hours),
            "Days away from work (DAFW, often called LTIR) (H)": rate(a.h, hours),
            "Job transfer or restriction (DJTR) (I)": rate(a.i, hours),
        },
    }
    if a.days_away is not None or a.days_restricted is not None:
        k = a.days_away or 0
        l_ = a.days_restricted or 0
        results["rates"]["Lost and restricted workday rate, (K+L) (industry measure, not BLS)"] = rate(k + l_, hours)
        results["days"] = {"K_days_away": k, "L_days_restricted": l_}

    one_case = rate(1, hours)
    if one_case >= 1.0:
        warnings.append(f"Small hours base: a single case adds {one_case:.1f} to each rate. Compare multi-year "
                        "totals (add up several years of cases and hours) for a steadier picture.")
    if a.g > 0:
        warnings.append("Deaths (column G) are included in TRIR but not in the BLS nonfatal TRC. Use the "
                        "BLS-comparable line when comparing to BLS industry averages.")
    results["warnings"] = warnings

    if a.json:
        print(json.dumps(results, indent=2))
        return 0

    print(f"Hours worked: {hours:,.0f}  ({hours_source})")
    print(f"Cases: G={a.g}  H={a.h}  I={a.i}  J={a.j}")
    print("Formula: (cases x 200,000) / hours worked\n")
    width = max(len(k) for k in results["rates"])
    for k, v in results["rates"].items():
        print(f"  {k:<{width}}  {bls_round(v):>6.1f}   (unrounded {v:.4f})")
    if warnings:
        print("\nNotes:")
        for w in warnings:
            print(f"  - {w}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
