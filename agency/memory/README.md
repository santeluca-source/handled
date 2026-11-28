# Department memory

Every department has one memory file. It holds the user's corrections, saved as rules. This is how the agency stops making the same mistake twice.

## How it works
1. Before every task, the department reads its memory file. Every brief from the Director reminds it.
2. When the user corrects a piece of work, the Director (or the department) adds a lesson.
3. The judge reads the department's memory and checks the lessons first. A repeated mistake is a serious defect.

## Format of a lesson
```
- 2026-03-14 — Thumbnails: never put text over the face. Why: the client said it hides the person. Source: log 2026-03-14
```

## Sections
- **Lessons**: rules that come from corrections, with the date and the reason.
- **User preferences**: fixed tastes and choices (fonts, tone, formats).
- **Mistakes not to repeat**: errors already made, with the cause.

## Rules
- One lesson per correction. Update an old lesson instead of adding a copy.
- Write the reason. A rule without a reason gets broken.
- No passwords, keys, tokens or personal documents in memory files.
