---
name: lesson
description: Save a user's correction as a lesson in the right department's memory, so the agency does not repeat the mistake. Use when the user types /lesson or corrects delivered work ("no, not like this", "next time do X").
---

# /lesson <department> <correction>

1. **Department.** Find which department made the work. If the user does not say, use the last delivery in today's log. If it is still unclear, ask one question.
2. **Read** `agency/memory/<department>.md`. Look for a lesson on the same topic.
3. **Write** the lesson under **Lessons**:
   `- YYYY-MM-DD — what to do or not do. Why: the user's reason. Source: log YYYY-MM-DD`
   - One rule, written as an instruction the department can follow.
   - If a lesson on the same topic exists, update it. Do not add a copy.
   - A fixed taste (font, tone, format) goes under **User preferences** instead.
4. **Judge too?** If the judge scored that work 8 or more, also add a lesson to `agency/memory/judge.md`: what it should have caught.
5. **Log** the lesson in `agency/log/<today>.md`.
6. **Tell** the user the exact line you saved and the file.

Only for a correction that applies to one client: write it in that client's card under **Notes**, not in the department memory.
