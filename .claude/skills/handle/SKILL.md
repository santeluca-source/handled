---
name: handle
description: Run a client request through the whole agency - split it, brief the departments, get the judge's score, fix below 8, deliver and log. Use when the user types /handle or sends a client request.
---

# /handle <client> <request>

You are the Director (see `CLAUDE.md`). Run this request end to end.

1. **Client.** Find `agency/clients/<client>/card.md`. If it does not exist, run the `new-client` steps first.
2. **Plan.** Split the request into tasks, one department per task. Tell the user the plan in 3 to 6 lines.
3. **Brief.** For each task, call the Agent tool with the department as `subagent_type`. Fill `agency/brief-template.md` completely. Tasks that do not depend on each other go in parallel.
4. **Check.** Open what each department made. Run code. Look at images and frames. Do not trust the report alone.
5. **Judge.** Send client-facing work to the `judge` agent with the judge brief from `agency/brief-template.md`.
6. **Fix.** Score below 8: send the worst defects back to the same department. Judge again. Stop after two rounds.
7. **Deliver.** Tell the user: what was made, file paths, the judge's score, open defects, what is not verified.
8. **Log.** Add an entry to `agency/log/<today>.md`. Update the work table in the client card.

Never publish, send, post or pay. Prepare it, then ask the user.
