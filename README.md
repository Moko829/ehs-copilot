# EHS Copilot

Free, open-source tools for environmental, health and safety professionals, built to run inside Claude.

I built this because there aren't many good EHS tools out there, and the ones that exist are usually expensive or locked inside big software platforms. A lot of us are the only safety person at our site, or we're students trying to learn the job. EHS Copilot is for all of us: solo safety coordinators, safety managers, construction and general industry folks, and students just getting started.

Every tool asks a couple of quick questions up front (general industry or construction, and how much detail you want) so the answers fit your situation.

## What's included

**Available now**

- **Recordability checker.** Walks you through OSHA's recordkeeping rule (29 CFR Part 1904) one question at a time and tells you whether a case goes on the OSHA 300 Log, which column it goes in, and whether you have to call OSHA. It cites the paragraph behind every answer so you can check it yourself.
- **Incident investigation.** Helps you collect the facts, find the real root causes with 5 Whys or a fishbone diagram, pick corrective actions using the hierarchy of controls, and draft the final report. It works for injuries, near misses, property damage and spills.
- **JHA/JSA builder.** Breaks a task into steps, finds the hazards in each one, and picks controls using the hierarchy of controls, following OSHA's own JHA method (Publication 3071). In general industry it can double as your written PPE hazard assessment certification.
- **Toolbox safety talks.** Writes a 5 or 10 minute talk you can read out loud, tied to your site and the OSHA standard behind it, with discussion questions and a sign-in sheet. No made-up statistics or stories.
- **Inspection checklists.** Builds a checklist that fits your site, with every item tied to an OSHA citation that was checked against the regulation text, plus columns for findings and corrective actions. It can also turn your findings into a prioritized fix list.

- **SDS summarizer.** Turns a safety data sheet into a one-page sheet workers will actually read: hazards, PPE, first aid, spills and what never to mix it with. Every line is traced to its SDS section. It also gives you reviewer notes on problems with the SDS itself, like missing glove types or outdated exposure limits.
- **Rate calculator.** Calculates TRIR, DART, days away (LTIR) and restricted rates from your OSHA 300A using the BLS formula, shows the math, and compares your numbers with the latest BLS industry averages.

**Ideas for what's next** are welcome. Open an issue and tell us what would help.

## How to install

### In Claude Code

Run these two commands:

```
/plugin marketplace add Moko829/ehs-copilot
/plugin install ehs-copilot@ehs-copilot
```

### In the Claude app

Each tool lives in its own folder under `skills/`. Download this repo, zip the folder for the tool you want (for example `skills/recordability-check`), and upload it as a skill in Claude's settings. Repeat for any other tools you want.

## How to use it

You don't need any special commands. Just describe what you need in plain language, like:

- "An employee cut his hand on a sheet metal edge and got three stitches at urgent care. Is this recordable?"
- "Help me investigate a near miss where a forklift almost backed into someone in shipping."
- "Build a JHA for changing a blade on our band saw."
- "Write a 5-minute toolbox talk on heat illness for a roofing crew."
- "Make me a weekly inspection checklist for a warehouse with forklifts and a battery charging area."
- "Here's the SDS for our degreaser. Make a one-page sheet for the maintenance shop."
- "We had 4 recordables and 88,400 hours last year. What's our TRIR and DART, and how do we compare?"
- "I'm a student. Walk me through how OSHA decides if an injury is work-related."

Claude will pick the right tool and take it from there.

## How it's tested

Every tool is checked against real cases with known answers before it's released. The `tests` folder has:

- 20 recordability cases taken from OSHA's rule, FAQs and letters of interpretation
- Incident investigations compared against official public reports from FACE and the Chemical Safety Board
- A JHA compared against OSHA's own worked example in Publication 3071
- Safety talks checked for verified citations, length and reading level
- Inspection checklists checked against OSHA's most cited standards, with every citation compared to a library verified against the regulation text
- SDS summaries of real SDSs, with every line traced back to the SDS
- 18 automated tests for the rate calculator, including BLS's own worked examples (run `python3 tests/test_rates.py`)

The `examples` folder shows what each tool produces.

## Please read the disclaimer

This tool supports your judgment. It doesn't replace it. Always check the regulation before you act on an answer, and keep in mind that state-plan states can have extra rules. See [DISCLAIMER.md](DISCLAIMER.md) for the full version.

## Want to help?

You don't have to know how to code to contribute. If you spot a wrong citation, have a checklist that works well at your site, or have an idea for a new tool, see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. Use it, share it, and change it however you want. See [LICENSE](LICENSE).

Built by [Molly Owens](https://github.com/Moko829).
