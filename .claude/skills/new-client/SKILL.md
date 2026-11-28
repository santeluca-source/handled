---
name: new-client
description: Set up a new client folder with a filled client card. Use when the user types /new-client or mentions a client that has no folder in agency/clients/.
---

# /new-client <name>

1. **Folder name.** Lowercase, words joined with dashes, no personal data in the name beyond the business name. Example: `rossi-bakery`.
2. **Check** that `agency/clients/<name>/` does not exist. If it exists, open its card and stop.
3. **Copy** `agency/clients/_template/` to `agency/clients/<name>/`.
4. **Fill** `card.md` with what the user gave you. Leave unknown fields empty. Do not guess emails, phone numbers or prices.
5. **Ask** for the missing facts that the first request needs, in one message, maximum 3 questions.
6. **Log** "new client <name>" in `agency/log/<today>.md`.

Never store passwords, ID documents or payment details in the card.
