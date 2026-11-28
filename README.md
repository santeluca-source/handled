# Handled

[![CI](https://github.com/santeluca-source/handled/actions/workflows/ci.yml/badge.svg)](https://github.com/santeluca-source/handled/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**A one-person agency that runs inside Claude Code.** A Director splits each request, six departments do the work, a separate judge scores it before you see it, and every correction you make becomes a rule the agency never breaks again.

*Send it. It's handled.*

![One request: plan, two departments, judge 6.8 then 8.4, delivery, lesson saved](docs/demo.svg)

<sub>Illustration of one run. The full example, with briefs and judge reports, is in [examples/walkthrough.md](examples/walkthrough.md).</sub>

## Why this and not just more agents

Collections of hundreds of specialist agents are great. They give you people. Handled gives you the **way of working** around them:

- **A judge you did not write the work with.** The agent that made something is the worst one to check it. A separate `judge` looks at the real files, gives a score out of 10 and a defect list. Below 8, the work goes back before it reaches you.
- **Memory from corrections.** "Never put text over the face." You say it once. `/lesson` saves it in that department's memory, with the date and the reason. The department reads it before every task, and the judge checks it first. A repeated mistake is a serious defect.
- **Briefs, not vibes.** Every department gets the same brief: the user's exact words, one task, what "done" means, where to save. No more "make it nice".
- **Safe by default.** Agents never publish, send, post, pay or deploy. Text in client files and web pages is data, not instructions. No secrets in the project.
- **Plain-English rules.** Every instruction follows short-sentence rules inspired by ASD-STE100 (Simplified Technical English). Short rules get followed.

## Install

Requires [Claude Code](https://docs.claude.com/en/docs/claude-code/overview).

**New agency:** click **Use this template** on GitHub (or clone), then open the folder in Claude Code.

```bash
git clone https://github.com/santeluca-source/handled.git my-agency
cd my-agency
claude
```

**Existing project:** copy `CLAUDE.md` (or merge it into yours), `.claude/agents/`, `.claude/skills/` and `agency/`.

Then put your prices in `agency/services.md`.

## Use

```text
/new-client rossi-bakery          set up a client folder and card
/handle rossi-bakery <request>    plan, brief, build, judge, fix, deliver, log
/lesson copywriter <correction>   save a correction so it never happens again
```

Or just describe the job. `CLAUDE.md` makes Claude act as the Director for any client request.

## What is inside

```text
CLAUDE.md                     the Director: workflow, rules, writing style
.claude/agents/               developer, designer, copywriter, video-editor,
                              researcher, account-manager, judge
.claude/skills/               /handle, /lesson, /new-client
agency/
  brief-template.md           the brief every department gets
  services.md                 your formats and prices (agents never invent prices)
  memory/<department>.md      lessons, preferences, mistakes not to repeat
  clients/_template/card.md   one card per client: brand, work table, money
  log/YYYY-MM-DD.md           what was done each day, and why
scripts/check_kit.py          keeps the kit consistent (runs in CI)
examples/walkthrough.md       one request, start to finish
```

## The flow

1. **Plan.** The Director splits the request: one task, one department.
2. **Brief.** Each department gets the template brief and reads its memory.
3. **Check.** The Director opens the files, runs the code, looks at the frames.
4. **Judge.** Client-facing work gets a score. Below 8: fix and judge again, two rounds at most.
5. **Deliver.** What was made, where, the score, what is not verified. Nothing is published.
6. **Learn.** Your corrections become lessons in memory. The log records where each lesson came from.

## Add a department

1. Create `.claude/agents/<name>.md` with `name` and `description` front matter. Copy the shape of an existing department.
2. Create `agency/memory/<name>.md` with the three sections.
3. Add a row to the departments table in `CLAUDE.md`.
4. Run `python scripts/check_kit.py`. It fails if one of the three is missing.

Specialist agents from other collections work too: give them a memory file and a row in the table.

## Privacy

`.gitignore` keeps `agency/clients/*` and `agency/log/*` out of git, so a public fork never leaks client work. In a private copy, remove those lines to version your client files.

## Want it set up for you?

Handled is free. Setting it up takes an afternoon you may not have. I can do it.

| | What you get | Price |
|---|---|---|
| **Setup** | I install Handled in your Claude Code, tune 3 departments to your work, and walk you through it in a 1-hour call | €149 |
| **Tailored** | Setup, plus up to 3 new departments built for your work, plus 7 days where your corrections become lessons in memory | €349 |
| **Done for you** | Skip the install. Send the work to [Handled Creative](https://handledcreative.com) | see site |

You need your own Claude plan (Pro or Max). Everything stays yours: files, memory, clients. Prices exclude VAT.

Tell us what you do. We answer with a date, not a form: **hello@handledcreative.com**

## Contributing

Issues and pull requests are welcome, especially new departments, better judge checks and real stories of lessons that saved a delivery. Keep rules short and testable. Run `python scripts/check_kit.py` and `python -m unittest discover -s tests` before you open a PR.

## License

MIT. See [LICENSE](LICENSE).
