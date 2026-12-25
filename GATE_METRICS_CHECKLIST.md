<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Gate Metrics Checklist — cern-portal-membrane

Executable version: `test_gate_metrics.py` (run with the noise tests).

## Metric definitions
- [ ] `acc` = fraction of 256 sites (16x16) whose final sign matches
  target `x0`, averaged over seeds. **Open-portal 0.5136 is accuracy**,
  not coupling ratio, transmittance, entropy budget, or gate weight.
  Chance is ~0.50; no-correction is 0.6521, so an open foreign portal
  is worse than doing nothing.
- [ ] `trusted` = fraction of 12 steps the gate was open (`g=1`),
  averaged over seeds. Aligned/open = 1.0, foreign/mimicry/none = 0.0.
- [ ] `observer_diff` / noise `state_diff` = mean absolute difference
  over the **full 16x16 state**, paired same-seed run with vs without
  observer. Not a state hash, not projected observables only.
- [ ] Estimated accuracy / symmetry error (noise observer) describe the
  **reading** `y = x + sigma*N(0,1)`, never the true state.

## Failure semantics
- [ ] Foreign/mimicry `trusted == 0.0` is a **hard fail-closed
  invariant**, not a soft count. Any value > 0 is an alert/failure:
  `sim.check_fail_closed()` raises `AssertionError`. No tolerance.
- [ ] Observer `state_diff != 0.0` in the read-only arm is a failure;
  the leaky control must show diff > 0.05 at sigma=1.0, proving the
  test can detect mutation.
- [ ] Gate is assumed by arm (key present/absent), not learned. A
  trusted=0 result therefore tests the deposit rule, not trust
  discovery. Learned/rotating-key gating is Infinity Membrane v4.3.

## Scope boundary
- [ ] Classical toy simulation only. CERN, portal, consciousness are
  metaphors. No claim about CERN, particle physics, portals, quantum
  mechanics, consciousness, nature, or any live/physical/institutional
  system. The architecture lesson (bounded interface, fail-closed
  gate, non-mutating observation) is an analogy, not infrastructure.
- [ ] One regime: 16x16, 35% damage, 12 steps, D2-symmetric target,
  aligned help carries truth (1.0 is a ceiling). Zero external
  replication.
