# Test cases: SDS summarizer and rate calculator

Last full run: December 2026, v0.3.0. Both skills pass after the fixes noted below.

## Rate calculator

### Automated known-answer tests

Run them from the repo root:

```
python3 tests/test_rates.py
```

**Result: 18 of 18 pass.** They include both of BLS's published worked examples:

| Case | Expected | Source | Result |
|------|----------|--------|--------|
| 7 cases, 400,000 hours | TRC 3.5 | BLS, "How to compute a firm's incidence rate" | Pass |
| 3 DART cases, 400,000 hours | DART 1.5 | Same BLS page | Pass |
| 11 cases, 130,000 hours | TRC 16.9 | BLS SOII 2006, Appendix C | Pass |
| 1 death + 2 nonfatal cases, 200,000 hours | TRIR 3.0, BLS-comparable TRC 2.0 | Deaths aren't in BLS's nonfatal rates | Pass |
| 1 case, 160,000 hours (exactly 1.25) | 1.3 | Rounds half up, not Python's default | Pass |
| 1 case, 20,000 hours | 10.0 plus a small-employer warning | | Pass |
| 3 cases over 3 years, 60,000 hours combined | 10.0 | OSHA letter of interpretation, August 23, 2016, on combining years | Pass |
| 50 employees, no hours given | 100,000 hours, flagged as an estimate | BLS says to use actual hours | Pass |
| 37 days away + 20 restricted, 400,000 hours | 28.5 | | Pass |
| Zero hours, no hours, negative cases | Rejected with an error | | Pass |

### Benchmarks

The 2025 BLS figures in the reference file come from the BLS news release of November 18, 2026: private industry TRC 2.3, days away 0.8, job transfer or restriction 0.5, and the 2025 TRC for 19 private industry sectors. DART is calculated as days away plus restricted (1.3), since the release lists those two separately. The reference file says so.

### Worked example

`examples/example-rates-report.md` runs a small fabrication shop through the skill. It shows the math for every rate, compares with the manufacturing sector and all private industry, points the user to their specific NAICS code (332312) instead of guessing that rate, and adds a 3-year combined view with a small-employer note.

**Result:** Pass.

## SDS summarizer

### Case 1: Acetone (Avantor, version 3.9, revised 2018)
### Case 2: Clorox Commercial Solutions Germicidal Bleach (revision 2, 2020)

Both are real, publicly posted SDSs. For each, every line on the worker sheet was traced back to an SDS section.

| Check | Acetone | Bleach |
|-------|---------|--------|
| Every worker-sheet line traced to an SDS section | Yes, after fix | Yes, after fix |
| First aid times kept exactly ("at least 15 minutes") | Yes | Yes |
| "Do not induce vomiting" kept | Yes | Yes ("unless a doctor says to," as on the SDS) |
| Incompatibles shown prominently | Oxidizers, acids | Toilet bowl cleaners, rust removers, acids, ammonia |
| Gaps flagged in reviewer notes | No glove material | No glove material, no reason given for "do not mix" |
| Regulatory problems flagged | Vacated 1989 limits (Table Z-1-A) listed next to the current PEL. 2018 revision predates the May 19, 2026 update date for substances | Glasses-only eye protection for a Category 1 eye-damage product used in a splash task. Eyewash needed under 1910.151(c). Diluted containers need labels |
| Outside facts kept off the worker sheet | Yes, after fix | Yes. The "toxic gas" warning is in the reviewer notes with two health department sources |

**Gaps found and fixed:**

- **The first drafts added things that weren't on the SDS.** The acetone sheet said "No smoking" and "don't wear a respirator unless you're fit-tested." Both are good advice, but neither came from this SDS's text. The first draft also listed a health hazard pictogram that couldn't be confirmed from the SDS text. The bleach spill section added "tell your supervisor." All of these were removed or moved to the reviewer notes. The skill now has an explicit line-by-line check: anything that can't be traced to an SDS section comes off the worker sheet.
- **Pictograms appear only as images in many PDF SDSs,** so a text extract can't name them. The skill now names the pictograms that follow from the Section 2 classification, marks them as inferred, and adds a reviewer note to check the label.

**Result:** Pass after fixes.

Full outputs: `examples/example-sds-summary-acetone.md` and `examples/example-sds-summary-bleach.md`

## Sources checked for this batch

- BLS incidence rate method and worked example: https://www.bls.gov/iif/overview/compute-nonfatal-incidence-rates.htm
- BLS 2025 SOII news release (November 18, 2026): https://www.bls.gov/news.release/archives/osh_11182026.htm
- OSHA HazCom compliance date extension, 91 FR 1695 (January 15, 2026): https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00653.htm
- Revocation of Table Z-1-A, 58 FR 35338 (June 30, 1993): https://www.osha.gov/laws-regs/federalregister/1993-06-30-0
- Washington State Department of Health, "Dangers of Mixing Bleach with Cleaners": https://doh.wa.gov/node/6001
