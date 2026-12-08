# Root cause methods

## 5 Whys

Start with the problem statement (what happened, stated as a fact) and ask "why did that happen?" Each answer becomes the next question. Five is a rule of thumb. Stop when you reach a cause that management can fix and that would prevent repeats, which might take three whys or seven.

Tips:

- Each answer has to be supported by facts from the investigation, not assumptions.
- If a "why" has two real answers, split it into two chains.
- If you land on a person ("he didn't lock out"), ask why that made sense to him at the time, or why nothing caught it.

Example (general industry):

1. Why was the operator's hand caught in the press? The guard was off.
2. Why was the guard off? It had been removed to clear a jam and not put back.
3. Why wasn't it put back? Putting it back takes about 15 minutes and jams happen several times a shift.
4. Why do jams happen so often? The feed guide is worn and nobody has scheduled a replacement.
5. Why wasn't it scheduled? The press isn't on the preventive maintenance list.

Root causes here: no PM program for the press, and a guard design that makes clearing jams impractical. "Operator removed the guard" is the immediate cause, not the root cause.

Example (construction):

1. Why did the worker fall from the ladder? The ladder slid out at the base.
2. Why did it slide? It was set on a wet, sloped slab and not secured.
3. Why wasn't it secured? The crew didn't have tie-offs or a ladder stabilizer on site.
4. Why not? The job's equipment list didn't include them.
5. Why not? Pre-task planning for this phase didn't look at access methods.

## Fishbone (Ishikawa) diagram

Put the incident at the "head" and draw a branch for each category of possible causes. Brainstorm causes on each branch, then dig into the ones the facts support.

Categories that work well for safety:

- **People:** training, experience, fatigue, staffing, communication
- **Methods:** procedures, permits, JHAs, work planning, how the job is really done vs. how it's written
- **Equipment:** tools, machines, guards, maintenance, design
- **Materials:** chemicals, parts, supplies, labeling, SDS, and hazardous properties (vapor density, flammable range, odor fatigue)
- **Environment:** lighting, weather, noise, housekeeping, layout, time of day
- **Management:** supervision, production pressure, inspections, previous near misses, resources

To show a fishbone in plain text:

```
People ─────────┐
Methods ────────┤
Equipment ──────┼──► Incident
Materials ──────┤
Environment ────┤
Management ─────┘
```

List the causes under each branch heading underneath the diagram.

## What-if analysis (optional)

Useful when the user wants to look at which safeguards should have stopped the incident, or to check other jobs for the same weakness. For each step of the task, ask "What if...?" (a valve fails, a step is skipped, the worker is new, the alarm doesn't sound), then list the likely cause, the consequence, the controls that exist today, and a recommendation. Use a table with those columns.

## Common traps

- Stopping at "human error" or "didn't follow procedure."
- Writing corrective actions that only say "retrain" or "discipline."
- Hindsight bias: judging decisions by what we know now.
- Treating the first plausible cause as the only cause.
- Skipping near misses. They have the same causes as injuries and cost nothing to learn from.
