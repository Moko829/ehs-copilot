#!/usr/bin/env python3
"""
Known-answer tests for skills/rate-calculator/scripts/rates.py.
Run from the repo root:  python3 tests/test_rates.py
"""
import contextlib
import io
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "skills", "rate-calculator", "scripts"))
import rates  # noqa: E402


def run(args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rates.main(args + ["--json"])
    return json.loads(out.getvalue())


def r1(x):
    return rates.bls_round(x)


passed = failed = 0


def check(name, got, expected):
    global passed, failed
    if got == expected:
        passed += 1
        print(f"PASS  {name}: {got}")
    else:
        failed += 1
        print(f"FAIL  {name}: got {got}, expected {expected}")


# 1. BLS worked example (bls.gov/iif/overview/compute-nonfatal-incidence-rates.htm):
#    7 cases, 400,000 hours -> 3.5. 3 DART cases -> 1.5.
res = run(["--hours", "400000", "--h", "2", "--i", "1", "--j", "4"])
check("BLS example TRC", r1(res["rates"]["TRC, BLS-comparable (nonfatal, H+I+J)"]), 3.5)
check("BLS example DART", r1(res["rates"]["DART (H+I)"]), 1.5)

# 2. Older BLS example (BLS Appendix C, 2006): 11 cases, 130,000 hours -> 16.9
res = run(["--hours", "130000", "--h", "3", "--i", "2", "--j", "6"])
check("BLS 2006 example TRC", r1(res["rates"]["TRC, BLS-comparable (nonfatal, H+I+J)"]), 16.9)

# 3. Deaths count in TRIR but not in the BLS-comparable TRC
res = run(["--hours", "200000", "--g", "1", "--h", "1", "--i", "0", "--j", "1"])
check("TRIR includes deaths", r1(res["rates"]["TRIR (all recordable cases, G+H+I+J)"]), 3.0)
check("BLS TRC excludes deaths", r1(res["rates"]["TRC, BLS-comparable (nonfatal, H+I+J)"]), 2.0)
check("Death warning shown", any("Deaths" in w for w in res["warnings"]), True)

# 4. Rounding: 1 case in 160,000 hours = 1.25 exactly -> BLS-style 1.3 (half up)
res = run(["--hours", "160000", "--j", "1"])
check("Half-up rounding", r1(res["rates"]["TRC, BLS-comparable (nonfatal, H+I+J)"]), 1.3)

# 5. Zero cases -> 0.0, no small-base warning at 400,000 hours
res = run(["--hours", "400000"])
check("Zero cases", r1(res["rates"]["TRIR (all recordable cases, G+H+I+J)"]), 0.0)
check("No small-base warning at 400k hours", any("Small hours base" in w for w in res["warnings"]), False)

# 6. Small employer: 20,000 hours, 1 case -> 10.0 and a warning
res = run(["--hours", "20000", "--j", "1"])
check("Small employer rate", r1(res["rates"]["TRC, BLS-comparable (nonfatal, H+I+J)"]), 10.0)
check("Small-base warning shown", any("Small hours base" in w for w in res["warnings"]), True)

# 7. Three-year combined rate: (1+0+2) cases over (20k+21k+19k) hours = 3*200000/60000 = 10.0
res = run(["--hours", "60000", "--j", "3"])
check("3-year combined rate", r1(res["rates"]["TRC, BLS-comparable (nonfatal, H+I+J)"]), 10.0)

# 8. Estimated hours are flagged
res = run(["--employees", "50", "--h", "1"])
check("Estimated hours value", res["hours_worked"], 100000.0)
check("Estimate warning shown", any("estimated" in w.lower() for w in res["warnings"]), True)

# 9. Workday rate from columns K and L: (37+20)*200000/400000 = 28.5
res = run(["--hours", "400000", "--h", "2", "--i", "1", "--days-away", "37", "--days-restricted", "20"])
check("Lost and restricted workday rate",
      r1(res["rates"]["Lost and restricted workday rate, (K+L) (industry measure, not BLS)"]), 28.5)

# 10. Bad input is rejected
for bad, label in ((["--hours", "0", "--j", "1"], "zero hours"), (["--j", "1"], "no hours or employees"),
                   (["--hours", "1000", "--h", "-1"], "negative cases")):
    try:
        with contextlib.redirect_stderr(io.StringIO()):
            rates.main(bad)
        check(f"Rejects {label}", "accepted", "rejected")
    except SystemExit as e:
        check(f"Rejects {label}", "rejected" if e.code != 0 else "accepted", "rejected")

print(f"\n{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
