# Recordability checker test cases

Each case has the facts, the answer OSHA's rule gives, and the citation. Run any case through the recordability-check skill and compare. If you change the skill, re-run these. If you find a case it gets wrong, add it here.

Last full run: December 2026, v0.1.0. Results: 20 of 20 pass after the fixes noted below.

| # | Facts | Expected answer | Citation | Result |
|---|-------|-----------------|----------|--------|
| 1 | Laceration from sheet metal, 3 sutures at urgent care, back to full duty next day | Recordable, "other recordable" column. Not reportable | 1904.7(b)(5)(ii)(D) | Pass |
| 2 | Same cut, closed with Steri-Strips, employee takes 200 mg ibuprofen on their own | Not recordable (first aid) | 1904.7(b)(5)(ii)(A), (D) | Pass |
| 3 | Doctor recommends 800 mg ibuprofen per dose for a sprain, no other treatment | Recordable (above 467 mg single dose) | 1904.7(b)(5)(ii)(A), OSHA FAQ 7-8 | Failed at first: the skill had no dose thresholds. Fixed, now passes |
| 4 | Doctor writes a prescription; employee never fills it | Recordable | OSHA letter of interpretation, Oct. 29, 2001 | Pass |
| 5 | Employee passes out for a few seconds in a hot warehouse, drinks water, finishes shift | Recordable (loss of consciousness), even though fluids alone are first aid | 1904.7(b)(6), (b)(5)(ii)(N) | Pass |
| 6 | Employee catches the flu from a coworker | Not recordable | 1904.5(b)(2)(viii) | Pass |
| 7 | Employee's car is rear-ended in the company parking lot while arriving for work | Not recordable | 1904.5(b)(2)(vii) | Pass |
| 8 | Employee driving a company forklift is hurt in the same parking lot during the shift, needs stitches | Recordable. The parking lot exception only covers commuting | 1904.5(a), (b)(2)(vii) | Pass |
| 9 | Staffing agency worker supervised day to day by your leads gets a cut that needs staples | Recordable on your log, not the agency's | 1904.31, 1904.7(b)(5)(ii)(D) | Pass |
| 10 | Fingertip amputation, treated in the ER and sent home | Recordable, and report to OSHA within 24 hours | 1904.39(a)(2), (b)(11) | Pass |
| 11 | Employee is coughing after a chlorine exposure; the on-site responder gives oxygen and the employee goes home after the shift | Recordable (oxygen given to someone with symptoms is medical treatment). Not reportable | OSHA Recordkeeping FAQ on oxygen, 1904.7(b)(5) | Failed at first: the skill missed the oxygen rule. Fixed, now passes |
| 12 | Doctor's note says "light duty" with no details, and the clinic won't clarify | Recordable as restricted work | 1904.7(b)(4)(vii) | Pass |
| 13 | Doctor recommends 3 days off; employee comes back the next day anyway | Recordable, days away column, record 3 days | 1904.7(b)(3)(ii) | Pass |
| 14 | 120 days away, then 90 days restricted | Days away column. Can stop counting at 180 combined | 1904.7(b)(3)(vii), OSHA FAQ | Failed at first: the skill only described the cap for days away. Fixed, now passes |
| 15 | Back pain from lifting, reported 3 days later, employee sees a chiropractor | Recordable. Enter it within 7 calendar days of learning about it | 1904.7(b)(5)(ii)(M), 1904.29(b)(3) | Pass |
| 16 | Infected cut leads to hospital admission 2 days after the injury | Recordable. Not reportable (admission more than 24 hours after the incident) | 1904.39(b)(6) | Pass |
| 17 | Supervisor learns at 4 p.m. that an employee was admitted to the hospital at 9 a.m. after a fall at work | Report within 24 hours of 4 p.m., when the employer learned of it | 1904.39(b)(7) | Failed at first: the skill didn't say when the clock starts. Fixed, now passes |
| 18 | Company with 8 employees all year; an employee loses an eye | No 300 Log required, but must report within 24 hours | 1904.1, 1904.39 | Pass |
| 19 | Self-employed farmer with no employees dies in a flash fire (Nebraska FACE 02NE004) | Not covered by the OSH Act. No log, no OSHA report | OSHA coverage FAQ | Failed at first: the skill assumed an employer. Fixed, now passes |
| 20 | After a fall, the hospital keeps the employee overnight for observation only; no treatment, discharged in the morning, X-rays negative | Not reportable (observation only). Not recordable unless another criterion is met | 1904.39(b)(10), 1904.7(b)(5)(i) | Pass |

## How the gray areas were handled

Cases 11, 17 and 20 have parts that depend on exact facts (whether the employee had symptoms, when the supervisor actually knew, whether anything beyond observation happened at the hospital). The skill correctly asked for those facts before deciding instead of guessing.
