# Contributing to EHS Copilot

Thanks for wanting to help! This project is for the whole EHS community, and it gets better every time someone who does this work shares what they know.

## You don't need to code

Most of this project is written in plain English. Each tool is a single `SKILL.md` file that tells Claude how to walk someone through a task. If you can write a safety procedure, you can improve one of these.

## Ways to help

**Report a problem.** If a tool cites the wrong regulation, gives an answer you know is off, or misses something important, open an issue on GitHub. Tell us what you asked, what it said, and what the right answer is (with the citation if you have it).

**Suggest a new tool.** Open an issue and describe the task, who does it, and what a good result looks like.

**Share your know-how.** Checklists, investigation tips, common mistakes you see in the field, and state-plan differences are all welcome. Open an issue or a pull request.

**Edit a skill directly.** If you're comfortable with GitHub, fork the repo, edit the `SKILL.md` file, and open a pull request. Keep these in mind:

- Cite the actual regulation (for example, 29 CFR 1904.7(b)(5)(ii)) for any compliance claim, and link to the source where you can.
- Write the way you'd explain it to a coworker. Plain words, no jargon for its own sake.
- Keep it useful for both general industry and construction, or say clearly which one it applies to.
- Don't add anything that encourages people to skip reporting, hide injuries, or discourage workers from reporting.

## Test cases

If you change a skill, run the cases in the `tests` folder through it and make sure they still pass. If you find a situation a skill gets wrong, the most helpful thing you can do is add it as a new test case with the right answer and the citation.

## Ground rules

Be kind and assume good intent. We're all here because we want people to go home safe.
