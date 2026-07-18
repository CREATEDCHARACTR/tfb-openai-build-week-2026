# Honey Instrument Receipt

Date: 2026-07-18
Use: internal selection evidence; exclude from the public submission package

## Observed instrument check

Command: `python3 -m honey.selftest`

Observed terminal line:

```text
HONEY SELF-TEST (Phase 0-6) PASS — 113/113 checks
```

The live `/health` endpoint returned:

```json
{"ok": true, "service": "tfb-honey-face"}
```

The live self-measurement reported a rate of `1.0` over two clear-cut
calibration cases and labeled its content hash as unsigned.

## Candidate research sweep

Honey's repository forage was run against eight candidates using the same
one-sentence product statement format. The sweep is useful only as a freshness
and scope-drift observation. It is not an outcome comparison: Honey currently
has no direct candidate oracle for these named product slugs.

Observed directional results:

| Candidate | Forage result | Freshness observation | Direct outcome oracle |
|---|---|---|---|
| TFB Bee | partial match | unknown in the active checkout | no |
| TFB Honey | matched | fresh | no, because the display name did not bind to the `honey` slug |
| Agent Garage | no match in the active checkout | unknown | no |
| La Font | matched | fresh | no |
| FREEWILL | matched | fresh | no |
| TFBthumb | matched | fresh | no |
| Code Mechanic | matched | aging | no |
| Character Forge | matched | fresh | no |

These observations cannot rank product quality. The active checkout does not
contain every candidate at its newest worktree head, so absence is not evidence
that a product is absent.

## Instrument wound

All eight research responses returned the identical sealed SHA
`211c299e2882581ee978db98073ddde5b63f1c6bc5a96b4ddac7cdc2f321f2e6`
despite differing system names, dossier counts, and reconciliation counts.

The observed current code passes research payloads through a sealing function
whose selected fields belong to measurement payloads. Those selected fields are
missing from research payloads, making distinct research results collide at the
semantic field-selection layer.

Disposition:

- do not cite the research hashes as integrity evidence;
- retain the live observations as unsealed directional evidence only;
- do not edit production Honey from this lane;
- give each contest edition a purpose-built outcome oracle and prove that
  different results produce different receipts.
