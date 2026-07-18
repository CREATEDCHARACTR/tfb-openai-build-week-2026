# Honey Contest Surface Measurements

Date: 2026-07-18
Scope: first-action reachability on live loopback contest editions

Honey's calibrated web-surface oracle measured each edition three times through
TFBthumb. The healthy case required the named first action to render, settle,
and remain reachable. The planted degrader required an additional nonexistent
control and had to fall to zero before the real cohort could be trusted.

| Edition | Named action | Rate | N | Settled | Calibration |
|---|---|---:|---:|---|---|
| Bee Contest Edition | `Test a claim` | 1.0 | 3 | all | held; healthy 1.0, degrader 0.0 |
| Agent Garage Contest Edition | `Run shop demo` | 1.0 | 3 | all | held; healthy 1.0, degrader 0.0 |

Observed Honey terminal state for both was `discharged` under this narrow goal.
That state means only that the measured first-action surface reached its declared
web goal on this local cohort. It does not establish model quality, accessibility
conformance, public hosting, security, novelty, or contest readiness.

The direct `measure_web_surface` call returned no receipt field. These are
therefore unsigned run observations, not sealed Honey jars. The exact directional
observations are retained here; no missing seal is implied.
