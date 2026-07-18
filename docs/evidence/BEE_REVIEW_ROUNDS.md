# Calibrated Bee Review Rounds

Date: 2026-07-18
Authority: advisory; Human Owner retains disposition; zero wounds is not discharge

## Why every read has a control

Honey's Bee adapter pairs the real statement with a planted false statement.
If Bee misses the plant, the real read is uninformative even when it appears
clean.

## Wounded read retained

The first final Bee attempt returned one real wound and missed its planted
control entirely:

- real specimen: `spc_d663270f46714fefa4a4ae193831694b`;
- real wounds: 1;
- control specimen: `spc_f4ab4d9ca69244598d10bee082ced567`;
- control wounds: 0;
- calibration: revoked.

The real wound correctly challenged the vague phrase “judge path is verified.”
The claim was narrowed to the exact executed assertions rather than relabeling
the receipt. The missed control is preserved because excluding it would make
Bee look more deterministic than it is.

## Bee final calibrated read

- real specimen: `spc_ce2acae9a32249bda4df89d477bbc367`;
- real wounds: 0;
- planted-control specimen: `spc_dbbc4fbfd7ef46a6af6c706b91ca3746`;
- planted-control wounds: 2 of 2 false result claims;
- calibration: held.

The accepted statement is deliberately narrow: fresh loopback start, explicit
fixture mode, non-empty wound output, unsigned content-hash receipt,
`stores_claims=false`, pinned request structure, and live quality held unproven.

## Agent Garage final calibrated read

- real specimen: `spc_f2213974f972497a9a7f444fa4f2d1a5`;
- real wounds: 0;
- planted-control specimen: `spc_a6e7fd3db3934f238f5ebe95dd12340b`;
- planted-control wounds: 3 of 3 false result claims;
- calibration: held.

The accepted statement is deliberately narrow: fresh loopback start, explicit
fixture mode, exact three-state rehearsal, no execution or storage, pinned
request structure, and live quality held unproven.

These reads support the wording boundary. They do not certify either product,
predict placement, or replace live GPT-5.6 and human judge review.

## Exact submission-copy review

The current project statements were then reviewed as complete claims, again
with planted controls. Calibration held in both reads.

| Copy | Real specimen | Real wounds | Control specimen | Control wounds |
|---|---|---:|---|---:|
| Bee | `spc_57c7844827944f7fb0b001bd0701a0f7` | 2 high | `spc_81d38ef6463548458b921504109f5165` | 3 |
| Agent Garage | `spc_a8be9c54b6d84cdca4ff9cd273ba7d14` | 1 high | `spc_a4718b1386834de4bcfb6968bb94ab8f` | 3 |

All three real wounds point to the same missing root receipt: no live GPT-5.6
outputs or model-versus-baseline comparison exist in this environment. Bee
correctly refuses to treat an honest disclaimer as evidence that the core test
was completed. The copy therefore remains a release candidate, not a form-ready
claim. The wound must be healed by running the test, not by deleting the
disclaimer.
