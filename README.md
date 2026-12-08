# EHS Copilot

Free, open-source tools for environmental, health and safety professionals, built to run inside Claude.

I built this because there aren't many good EHS tools out there, and the ones that exist are usually expensive or locked inside big software platforms. A lot of us are the only safety person at our site, or we're students trying to learn the job. EHS Copilot is for all of us: solo safety coordinators, safety managers, construction and general industry folks, and students just getting started.

Every tool asks a couple of quick questions up front (general industry or construction, and how much detail you want) so the answers fit your situation.

## What's included

**Available now**

- **Recordability checker.** Walks you through OSHA's recordkeeping rule (29 CFR Part 1904) one question at a time and tells you whether a case goes on the OSHA 300 Log, which column it goes in, and whether you have to call OSHA. It cites the paragraph behind every answer so you can check it yourself.
- **Incident investigation.** Helps you collect the facts, find the real root causes with 5 Whys or a fishbone diagram, pick corrective actions using the hierarchy of controls, and draft the final report. It works for injuries, near misses, property damage and spills.

**Coming next**

- JHA/JSA builder
- Toolbox safety talk generator
- Inspection and audit checklists tied to 1910 and 1926
- SDS summarizer for one-page worker sheets
- TRIR, DART and LTIR rate calculator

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
- "I'm a student. Walk me through how OSHA decides if an injury is work-related."

Claude will pick the right tool and take it from there.

## How it's tested

Every tool is checked against real cases with known answers. The `tests` folder has 20 recordability cases taken from OSHA's rule, FAQs and letters of interpretation, plus incident investigations compared against official public reports from FACE and the Chemical Safety Board. The `examples` folder shows a full investigation report the tool produced.

## Please read the disclaimer

This tool supports your judgment. It doesn't replace it. Always check the regulation before you act on an answer, and keep in mind that state-plan states can have extra rules. See [DISCLAIMER.md](DISCLAIMER.md) for the full version.

## Want to help?

You don't have to know how to code to contribute. If you spot a wrong citation, have a checklist that works well at your site, or have an idea for a new tool, see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. Use it, share it, and change it however you want. See [LICENSE](LICENSE).

Built by [Molly Owens](https://github.com/Moko829).
