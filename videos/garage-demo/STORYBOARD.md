# Agent Garage Contest Demo — Storyboard

**Format:** 1920×1080 landscape
**Audio:** Kokoro voiceover; no music until a clean narration mix exists
**VO direction:** confident workshop foreman, warm but exact
**Style basis:** `DESIGN.md`

Global guardrails: every color is an authority state; the robot stays inactive;
no beat depicts credentials or a live tool. Primary transition is a mechanical
push-slide. A shutter of black workshop bars marks topic changes.

## Asset Audit

| Asset | Type | Beat | Role |
|---|---|---:|---|
| `captures/garage/screenshots/scroll-000.png` | Product screenshot | 1, 2, 6 | Hero, robot, and final brand frame |
| `captures/garage/screenshots/scroll-051.png` | Product screenshot | 2, 3 | Actual three-state intake |
| `captures/garage/screenshots/scroll-100.png` | Product screenshot | 5 | Materiality and inactive-package boundary |

All captured screenshots are used; CSS robot geometry and state cards supply
the remaining visual assets.

## Beat 1 — The brake (0.00–6.26s)

The cyan grid and actual robot screenshot fill the right half while huge cream
type on the left asks what the agent can do. An orange BRAKE block stamps over
the sentence. The robot's antenna light stays dim and an OFFLINE tag remains
bolted to its chest.

Techniques: screenshot Ken Burns motion, typography stamp, finite antenna pulse.
Transition: mechanical push-slide left.

## Beat 2 — Three bins before one bot (6.26–13.00s)

The actual intake screenshot becomes a full workbench. Green MAY, yellow REVIEW,
and red NEVER bins pull forward in shallow perspective. Mission text travels
down a black rail but stops before the robot. A LOCKED SHOP FIXTURE tag lands in
the upper corner.

Techniques: perspective cards, line drawing, state-color choreography.
Transition: shutter bars reveal the compiled package.

## Beat 3 — Compile the operating contract (13.00–27.82s)

Four capability plates assemble one by one. Each plate visibly fills three
fields: TRIGGER, AUTHORITY, STOP. The reply-drafter plate clicks into yellow;
the ticket-writer plate locks red. A JSON package outline forms behind them but
never becomes a running bot.

Techniques: typing, mechanical slot motion, structured-data outline.
Transition: push-slide down to the rehearsal belt.

## Beat 4 — Rehearse the stop (27.82–43.00s)

A four-step conveyor crosses the frame. Read redacted tickets: green. Rank a
brief: green. Draft customer language: yellow review tray. Close a ticket: the
belt stops against a red gate. The final artifact is an unsent draft and a human
handoff card.

Techniques: conveyor motion, state counter, collision stop. Transition: black
workshop-bar shutter to the receipt wall.

## Beat 5 — Download the inactive package (43.00–55.82s)

The package becomes a tangible JSON artifact on a black work surface. The
authority states, stop conditions, boundary-test count, and human handoff are
visible as inspectable fields. A disconnected tag makes clear that download is
not deployment.

Techniques: code typing, package slide, disconnected boundary rail. Transition:
mechanical push into the receipt wall.

## Beat 6 — Inactive by design (55.82–73.36s)

The third captured screenshot is pinned to a cream wall. Four receipts bolt in:
`gpt-5.6-sol`, `strict schema`, `store: false`, `executes tools: false`. A red
fifth plate states `LIVE RECEIPT PENDING API KEY`. The downloaded JSON icon sits
on the bench, visibly disconnected from the robot.

Techniques: screenshot perspective, bolt-in labels, connection-line refusal.
Transition: slow push back to the hero bay.

## Beat 7 — Closing (73.36–75.29s)

The robot hero returns. “BUILD THE BOUNDARY” enters first; “BEFORE THE BOT”
lands in safety orange. The antenna stays dark. Final fade goes to cream.

Techniques: two-register kinetic type, rule drawing, restrained final fade.

## Production Architecture

```
garage-demo/
├── index.html
├── DESIGN.md
├── SCRIPT.md
├── STORYBOARD.md
├── narration.wav
├── transcript.json
└── captures/garage/
```
