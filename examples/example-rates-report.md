# Example: injury and illness rate report

This is what the rate-calculator skill produced for a small structural steel fabrication shop (manufacturing) with about 45 employees. The numbers are made up for this example. The math was run with `skills/rate-calculator/scripts/rates.py`.

**Given:** Form 300A for 2025 shows 88,400 hours worked. Column G (deaths) 0, H (days away) 1, I (job transfer or restriction) 1, J (other recordable) 2. Days away (K) 12, days restricted (L) 21. For 2023 to 2025 combined: 260,900 hours, H 2, I 2, J 4.

---

## 2025 rates

Formula: (cases × 200,000) ÷ 88,400 hours

| Rate | Cases | Math | Rate |
|------|-------|------|------|
| TRIR / TRC (G+H+I+J) | 4 | 4 × 200,000 ÷ 88,400 | **9.0** |
| DART (H+I) | 2 | 2 × 200,000 ÷ 88,400 | **4.5** |
| Days away, DAFW / LTIR (H) | 1 | 1 × 200,000 ÷ 88,400 | **2.3** |
| Restricted or transferred, DJTR (I) | 1 | 1 × 200,000 ÷ 88,400 | **2.3** |
| Lost and restricted workday rate (K+L days) | 33 days | 33 × 200,000 ÷ 88,400 | **74.7** |

There were no deaths, so TRIR and the BLS-comparable TRC are the same.

## How this compares (BLS 2025 data, released November 18, 2026)

| Rate | Your shop | Manufacturing sector | All private industry |
|------|-----------|----------------------|----------------------|
| TRC | 9.0 | 2.5 | 2.3 |
| DART | 4.5 | not in the summary release | 1.3 |
| Days away | 2.3 | not in the summary release | 0.8 |

Your 2025 rates are well above both benchmarks.

**A more specific comparison:** structural steel fabrication has its own NAICS code (332312), and its rate can be quite different from the manufacturing average. Look it up in the BLS detailed industry tables at https://www.bls.gov/iif/nonfatal-injuries-and-illnesses-tables.htm (Table 1) before using this comparison in a bid or report.

## 3-year view (2023 to 2025 combined)

| Rate | 2023 to 2025 |
|------|--------------|
| TRC | 6.1 |
| DART | 3.1 |
| Days away | 1.5 |

## What this means

At 88,400 hours a year, each recordable case adds 2.3 to your TRC, so one bad year swings the number a lot. The 3-year rate (6.1) is a steadier picture and is still more than twice the manufacturing average. That's worth digging into. Look at what the eight cases over three years have in common (task, body part, time of shift). The incident-investigation skill can help with the ones that haven't been investigated.

Rates are lagging indicators. Track leading ones alongside them, like near misses reported, safety walks completed and corrective actions closed on time.

**For bids and prequalification forms:** use the exact definition and year the form asks for. Many forms want TRIR and DART for each of the last three years separately, not combined.
