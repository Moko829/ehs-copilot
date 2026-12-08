# Test cases: JHA builder, safety talks, inspection checklists

Last full run: December 2026, v0.2.0. All three skills pass after the fixes noted below.

## Citation check (all three skills)

Every paragraph-level citation in the inspection-checklist library was checked against the regulation text on osha.gov. A script then pulled every citation out of the five example outputs in `examples/` and compared them to the library.

**Result:** 0 citations outside the verified library. Four items cite a section only and are marked "(confirm paragraph)" or "best practice," which is what the skill tells it to do when it isn't sure of the paragraph.

**Six citation traps turned up while building the library.** Some were first guesses that turned out wrong when checked against the regulation, and one comes from an older OSHA publication. They're listed at the bottom of `skills/inspection-checklist/references/citation-library.md` so contributors don't repeat them:

- 1926.1053(b)(12) requires nonconductive side rails near energized equipment (the first draft said conductive).
- The one-hand rule on ladders is 1926.1053(b)(21), not (b)(22).
- The hazard communication portable container exemption is 1910.1200(f)(8), not (f)(9).
- Unused electrical box openings are 1910.305(b)(1)(ii). An older OSHA publication cites (b)(1)(i).
- Anchoring fixed machinery is its own paragraph, 1910.212(b).
- 1910.178 has no eyewash requirement of its own. Battery area eyewash comes from 1910.151(c).

## JHA builder

### Case 1: Grinding iron castings (OSHA 3071 worked example)

**Source:** OSHA Publication 3071, *Job Hazard Analysis*, which walks through this exact job.

**What OSHA's example found:**

| OSHA hazard | OSHA's controls | Did the skill find it? |
|-------------|-----------------|------------------------|
| Dropping a 15 lb casting on the foot | Table next to the grinder, steel-toe shoes with arch protection, better-gripping gloves, pickup device | Yes. Raised parts box, pickup device, steel-toe shoes with metatarsal protection |
| Cuts from sharp burrs and edges | Clamp-type pickup device, snug cut-resistant gloves that won't catch in the wheel | Yes, same controls |
| Back strain lifting from the floor | Move castings to waist height, train not to twist, rearrange the workstation | Yes, same controls, ranked engineering first |

**What the skill added that OSHA's example didn't cover:** wheel breakage and flying fragments, the 1/8 inch work rest and 1/4 inch tongue guard gaps (1910.215), face shields, dust and local exhaust, noise, vibration, and a pre-shift grinder check with "stop work if" conditions. It also added the PPE certification block under 1910.132(d)(2).

**Gap found and fixed:** the noise and dust controls in this output depended on measurements nobody had taken. The output handled that correctly ("check noise levels"), but nothing in the skill required it, so a different run could have just listed hearing protection as required. The skill now says to measure noise, chemical exposure or weight before deciding on controls that depend on them.

**Result:** Pass. All three of OSHA's hazards were found with matching controls.

Full output: `examples/example-jha-grinding-castings.md`

## Safety talks

### Case 1: Forklift and pedestrian safety (warehouse, general industry, 5 minutes)
### Case 2: Ladder safety (commercial construction, 5 minutes)

**Checks run on each talk:**

| Check | Forklift talk | Ladder talk |
|-------|---------------|-------------|
| Every citation verified | Yes (1910.178(l), (m)(2), (m)(3), (m)(5)(i)) | Yes (1926.1053(b)(1), (b)(5)(i), (b)(13), (b)(16), (b)(20) to (b)(22), 1926.1060) |
| Statistics traceable to a named source | Only OSHA's Top 10 list, cited | Only OSHA's Top 10 list, cited |
| Made-up incidents presented as real | None (used the user's own near miss) | None (used a clearly labeled "Picture this" scenario) |
| Script length (target 350 to 500 words for 5 minutes) | 385 words | 374 words |
| Estimated reading level (target 8th grade or lower) | About grade 4 | About grade 4 |
| Training note for standards with formal training rules | Yes, 1910.178(l) | Yes, 1926.1060 |

**Gaps found and fixed:**

- **Two claims the skill's own rules don't allow.** The first drafts said these standards are in OSHA's Top 10 "every year," which the sources don't support (they only show recent years), and the forklift talk compared a forklift's weight to a pickup truck's with no source. Both were rewritten to stick to what can be verified.
- **Length targets were too long.** The first version of the guide aimed for 450 to 650 words for a 5-minute talk. At normal speaking speed that's 3.5 to 5 minutes of script before any discussion. The targets are now 350 to 500 words for 5 minutes and 750 to 1,000 for 10 minutes, and the skill counts words before delivering.

**Result:** Pass after fixes.

Full outputs: `examples/example-safety-talk-forklift-pedestrians.md` and `examples/example-safety-talk-ladders.md`

## Inspection checklists

### Case 1: Distribution warehouse with forklifts, battery charging, docks and a maintenance shop (weekly)
### Case 2: Two-story commercial building under construction (daily)

**Coverage check against OSHA's FY2026 preliminary Top 10:**

| Top 10 standard | Applies to warehouse? | Covered? | Applies to construction site? | Covered? |
|-----------------|-----------------------|----------|-------------------------------|----------|
| 1926.501 Fall protection | No | n/a | Yes | Yes |
| 1910.1200 Hazard communication | Yes | Yes | n/a (construction uses 1926.59) | n/a |
| 1910.147 Lockout/tagout | Yes (maintenance shop) | Yes, after fix | n/a | n/a |
| 1926.451 Scaffolding | No | n/a | Yes | Yes |
| 1926.1053 Ladders | No | n/a | Yes | Yes |
| 1910.134 Respiratory protection | No respirators in use | n/a | n/a | n/a |
| 1910.178 Forklifts | Yes | Yes | No forklifts | n/a |
| 1926.503 Fall protection training | n/a | n/a | Yes | Moved to the records check, noted on the form |
| 1926.102 Eye and face protection | n/a | n/a | Yes | Yes |
| 1910.212 Machine guarding | Yes | Yes | n/a | n/a |

**Gap found and fixed:** the first warehouse checklist had no lockout items, even though there's a maintenance shop and lockout is OSHA's third most cited standard. The skill now adds observable lockout items whenever maintenance or servicing happens on site, and the example was updated.

**Result:** Pass after fix. Every citation came from the verified library or was marked for confirmation.

Full outputs: `examples/example-checklist-warehouse.md` and `examples/example-checklist-construction.md`
