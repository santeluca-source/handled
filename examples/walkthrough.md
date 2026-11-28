# Walkthrough: one request, start to finish

A fictional client, to show the flow. "Rossi Bakery" is invented.

## 1. The request
> /handle rossi-bakery We launch a sourdough box on Friday. I need an Instagram post and a 20-second Reel script.

## 2. The Director's plan
```
Two tasks, in parallel:
- copywriter: post caption + 20 s Reel script (voice: warm, simple, local)
- designer: 1080x1350 post image, brand colours from the card
Then the judge checks both. Delivery today.
```

## 3. A brief (Director → designer)
```
Department: designer
Client: rossi-bakery — read agency/clients/rossi-bakery/card.md
Memory: read agency/memory/designer.md before you start.
User's request (exact words): "We launch a sourdough box on Friday. I need an Instagram post..."
Your task: one 1080x1350 launch post for the sourdough box.
Done means:
- PNG 1080x1350, brand palette only
- the date "Friday" readable at phone size
Inputs: agency/clients/rossi-bakery/assets/box-photo.jpg
Save to: agency/clients/rossi-bakery/design/
Report back: files, how you verified them, assumptions, not verified.
```

## 4. The judge, first round
```
Score: 6.8 — fix before delivery
Defects:
1. design/launch-post.png — "Friday" is 28 px tall on a 390 px screen: unreadable. Make it at least 2x.
2. copy/reel-script.md — 71 words for 20 s: too many (max ~50). Cut the middle part.
3. design/launch-post.png — warm glow behind the headline lowers contrast (memory lesson 2026-03-02). Remove it.
Done well: the photo crop, the hook of the script.
Not verified: colours on a real phone.
```
Defect 3 is a repeated mistake: the designer's memory already had that lesson. The judge checks memory first, so it caught it.

## 5. Fix, second round
```
Score: 8.4 — ready
Open: none. Not verified: colours on a real phone.
```

## 6. Delivery to the user
```
Done for rossi-bakery:
- design/launch-post.png (1080x1350)
- copy/caption.md, copy/reel-script.md (49 words, ~20 s)
Judge: 8.4/10 after one fix round. Not verified: colours on a real phone.
Nothing was posted. Say "post it" when you want to publish.
```

## 7. The user corrects
> The post is fine but never use the word "artisanal", our customers find it fake.

```
/lesson copywriter never use "artisanal"
```
Saved in `agency/memory/copywriter.md`:
```
- 2026-03-14 — Never use the word "artisanal" in copy. Why: the client says its customers find it fake. Source: log 2026-03-14
```
This lesson is only about one client's audience, so a better place is the client card. `/lesson` asks itself that question: if it applies to one client only, it goes in `card.md` under **Notes**.

Next week, the copywriter reads its memory and the client card before writing. The judge checks the same lessons first.
