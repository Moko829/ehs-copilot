# Incident investigation test cases

These cases come from real, public investigations, so we can compare what the skill finds against what the official investigators found.

Last full run: December 2026, v0.1.0.

## Case 1: Farmer killed by propane/methane flash fire (Nebraska FACE 02NE004, 2002)

**Source:** Nebraska Workforce Development, Department of Labor, FACE Investigation 02NE004, November 6, 2002.

**Facts given to the skill:** A farmer smelled propane before entering a hog farrowing shed, shut the tank off and opened doors. He and his wife found a broken quarter-turn shutoff valve on the propane line, took it apart, and reconnected the pipe without a valve because they had no replacement. The pit exhaust fans on the side with the piglets were set to low to keep them warm. About 30 to 45 minutes after first smelling gas, the propane was turned back on and he lit the heaters with matches. The south side flashed. Investigators later found a crack in the valve, a floor drain that carried the heavier-than-air propane only into the south manure pit, where it mixed with methane, and no gas detectors anywhere in the building.

**What the official investigators recommended:**

1. Install gas leak detectors
2. Have atmospheric testing equipment and train people to use it
3. Allow enough time to ventilate before re-entry and test the air
4. Check every joint, valve and pipe for leaks before relighting

**What the skill produced:** see `examples/example-investigation-propane-flash-fire.md`.

**Comparison:**

| Official recommendation | Did the skill find it? |
|-------------------------|------------------------|
| Gas detectors | Yes (engineering control) |
| Atmospheric testing equipment and training | Yes (meter plus written restart procedure) |
| Ventilation time and testing before re-entry | Yes (test to below 10% LEL before re-entry) |
| Leak check before relighting | Yes (soap test of every fitting) |

The skill also found three things the official report didn't list as recommendations: the floor drain that carried propane straight into the pit, open-flame (match) lighting of the heaters, and an owner repair with no replacement part on hand. It ranked controls with the hierarchy of controls and put the drain fix and detectors above the procedure changes.

**Gaps found and fixed during this test:** the skill originally assumed an employer and said an OSHA report "may" be required. It now checks coverage first, since self-employed farmers aren't covered by the OSH Act. It also now prompts for gas properties like vapor density and odor fatigue, which were central to this case.

**Result:** Pass. All four official recommendations matched.

## Case 2: Little General Store propane explosion (CSB report 2007-04-I-WV)

**Source:** U.S. Chemical Safety and Hazard Investigation Board, 2008. Used as a cross-check against an ENHS 320 student analysis of the same incident.

**Facts given to the skill:** During a tank-to-tank transfer, an uncertified junior technician working alone removed a plug from a defective liquid withdrawal valve. Propane flowed out for about 28 minutes and collected in the store through a roof overhang above a tank that sat against the building, closer than the required separation distance. Responders treated it as a leak to secure, not an evacuation.

**What the skill did:**

- Found the same four causal factors as the CSB: the valve defect, tank placement, technician training and supervision, and responder training.
- When given a list of recommendations that were all administrative (procedures, audits, training), it flagged that and suggested higher-level controls alongside them: moving the tank to meet separation distance (engineering), replacing or recalling the defective valve model (engineering), and gas detection in occupied buildings near tanks (engineering).
- Split actions into corrective (this tank, this valve) and preventive (every installation the supplier services).

**Gap found and fixed during this test:** the skill had no prompt to separate corrective from preventive actions, which the ENHS 320 course and many company forms use. Added.

**Result:** Pass.

## Interview guidance check

The skill's interview tips were compared against OSHA's "A Step-by-Step Guide: Incident Investigations" (produced under OSHA grant SH-22246-11-60-F-11). One conflict was found and fixed: the skill originally suggested interviewing at or near the scene, and the OSHA guide says to use a quiet private room away from the scene. The skill now also asks about staffing, production pressure, overtime, earlier near misses, concerns raised before the incident, the language training was given in, and PPE, all of which are in the OSHA guide's question list.
