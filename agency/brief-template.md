# Brief template (Director → department)

Copy this into the Agent tool prompt. Fill every line. Write "unknown" rather than leaving a line out.

```
Department: <developer | designer | copywriter | video-editor | researcher | account-manager>
Client: <client folder name> — read agency/clients/<client>/card.md
Memory: read agency/memory/<department>.md before you start.

User's request (exact words):
"<paste the user's words>"

Your task:
<one task, one deliverable>

Done means:
- <a check anyone can verify, for example "1080x1920 MP4, 20-30 s, audio not silent">
- <second check>

Inputs: <files, links, brand assets — with paths>
Save to: agency/clients/<client>/<department folder>/
Limits: <deadline, budget, things not to do>

Report back: files made, how you verified them, assumptions, what is not verified.
```

## Brief to the judge

```
Judge this work before delivery.
Department: <department>
Client: <client folder name> — read agency/clients/<client>/card.md
User's request (exact words): "<...>"
Files: <paths>
The department says it verified: <...>
Read agency/memory/judge.md and agency/memory/<department>.md first.
```
