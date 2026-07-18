# Bee Contest Demo — Storyboard

**Format:** 1920×1080 landscape
**Audio:** Kokoro voiceover; no music until a clean narration mix exists
**VO direction:** calm investigative editor, precise and unsensational
**Style basis:** `DESIGN.md`

Global guardrails: paper stays warm; wound red is semantic; every beat retains
a visible receipt or boundary label; fixture status stays on screen whenever a
sample result is shown. Primary transition is an editorial push-slide. A red
stamped block is the topic-change accent.

## Asset Audit

| Asset | Type | Beat | Role |
|---|---|---:|---|
| `captures/bee/screenshots/scroll-000.png` | Product screenshot | 1, 2, 6 | Recognizable masthead and closing frame |
| `captures/bee/screenshots/scroll-073.png` | Product screenshot | 2 | Actual claim intake surface |
| `captures/bee/screenshots/scroll-100.png` | Product screenshot | 5 | Model-materiality and human-boundary proof |

All three captured screenshots are used. There are no downloaded logos or image
assets; typography, paper geometry, rules, and the screenshots carry the film.

## Beat 1 — The overclaim (0.00–7.24s)

The viewer enters a moving evidence room. The actual Bee masthead drifts behind
a foreground claim card reading “ready for every repository.” A red editorial
underline draws under “every.” Claim card, receipt tag, page number, evidence
rail, and two paper corners enter independently. Screenshot slowly pushes in.

Techniques: screenshot Ken Burns motion, SVG-like rule drawing with scaleX,
per-word kinetic emphasis. Transition: black editorial panel pushes left.

## Beat 2 — Put it on the table (7.24–11.74s)

The intake screenshot fills a bordered right-hand plate while claim and evidence
arrive as two physical paper strips on the left. A “LOCKED SAMPLE” stamp lands
only after the form is visible. The evidence rail draws from CLAIM toward WOUND.

Techniques: layered screenshot crop, paper slide, stamp impact. Transition:
push-slide up as the specimen is carried into analysis.

## Beat 3 — Separate / preserve / falsify (11.74–23.90s)

The claim splits into three clauses. One receives a black SURVIVES tab; one gets
a red WOUND tab; one remains gray and HELD. An amber reality-test card types in:
“3 unseen repositories · pass condition declared first.” A thin connector draws
from the wounded clause to the test.

Techniques: kinetic text split, typing, connector drawing. Transition: red
staggered-block wipe signals the move from diagnosis to demonstration.

## Beat 4 — The smallest test (23.90–36.54s)

A split frame shows “1 repository passed” on the left and “every repository” on
the right. The universal claim collapses into three labeled unseen-repository
tiles and a binary pass condition. A boring-explanation card stays visible:
“the result may be local.” The visual ends with one amber TEST NEXT button.

Techniques: counter, card decomposition, boundary-state color. Transition:
editorial push-slide into the product receipt.

## Beat 5 — What the receipt does not mean (36.54–57.10s)

The third captured screenshot sits as a large, slightly tilted print. In front,
four monospace chips appear in priority order: `gpt-5.6-sol`, `strict schema`,
`store: false`, `human disposition`. A fifth red chip states `LIVE RECEIPT
PENDING API KEY`. Nothing is hidden by the glamour shot.

Techniques: screenshot perspective, tabular receipt chips, status pulse.
Transition: slow paper crossfade to the closing masthead.

## Beat 6 — Closing (57.10–59.61s)

The actual hero screenshot returns, cropped tightly. “Confidence is not
evidence” enters one phrase at a time. A final underline draws beneath “Hunt the
claim.” The last half-second fades to warm paper.

Techniques: per-phrase typography, rule drawing, restrained final fade.

## Production Architecture

```
bee-demo/
├── index.html
├── DESIGN.md
├── SCRIPT.md
├── STORYBOARD.md
├── narration.wav
├── transcript.json
└── captures/bee/
```
