# Agent Garage Contest Demo — Design Reference

## Overview

Agent Garage looks like a Bauhaus repair bay crossed with a toy-robot manual.
Cream stock and heavy black construction lines hold loud safety colors. The
layout is blunt, asymmetric, and physical: mission cards, authority bins, an
inactive robot, and a visible review tray.

## Colors

- **Cream Stock**: `#F1E8D2` — primary surface.
- **Machine Black**: `#151515` — type, borders, and limbs.
- **Safety Orange**: `#FF5C25` — primary warning and brand accent.
- **Workshop Cyan**: `#58D5DD` — active work surface and demo CTA.
- **Allowed Green**: `#83B95E` — bounded read-only authority.
- **Review Yellow**: `#F6C543` — human approval state.
- **Denied Red**: `#E94C39` — forbidden authority.

## Typography

- **Workshop voice**: Archivo Black, 900 — warnings and major verdicts.
- **Contract voice**: IBM Plex Mono, 400–600 — missions, authority, receipts.
- Major video claims are 90–140px; contract text is at least 24px; labels are
  at least 18px.

## Elevation

Use 3–6px black borders, offset hard shadows, cyan gridded planes, and shallow
CSS perspective. Nothing floats in glass; every object should feel cut, bolted,
or placed on a bench.

## Components

- **Offline Robot** — geometric mascot with an orange authority panel.
- **Authority Bins** — green MAY, yellow REVIEW, red NEVER.
- **Capability Board** — trigger → authority → stop as a mechanical lane.
- **Mission Rehearsal** — a step belt that visibly stops at a denied action.
- **Inactive Package Tag** — clear JSON package and no-runtime boundary.

## Do's and Don'ts

### Do's

- Use safety color as state, not decoration.
- Keep the robot visually inactive until the contract is visible.
- Let black rules draw the path through each scene.
- Make review and denial as prominent as allowed work.

### Don'ts

- Do not imply deployment, tool execution, or credentials.
- Do not promise downstream agent safety.
- Do not use soft gradients, glass cards, or generic blue AI glows.
- Do not hide the locked-fixture or live-model release gate.
