<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Prereg — Noise observer (classical toy, frozen before code)

CERN, portal, and consciousness are metaphors only. No claim about CERN,
particle physics, portals, quantum mechanics, consciousness, or nature.
This tests one narrow thing: what happens when the read-only observer
channel itself is noisy.

## Setup (frozen)

- Same base repair as `sim.py`: 16x16 doubly symmetric (D2) sign target,
  35% sign damage + 0.3 Gaussian noise, 12 steps, aligned help with key,
  deposit `0.35 * (source + 0.5 * rot180(source))` through tanh.
- Observer read at every step: `y_t = x_t + sigma * N(0,1)`, drawn from a
  **separate RNG stream** so observer noise cannot perturb the base run.
- Sigma sweep: 0, 0.1, 0.3, 0.6, 1.0.
- Seeds: A = 25122000+i, B = 25123000+i, n=64 per arm per seed set.
- Arms:
  - `readonly` — observer reads `y_t`, never writes state.
  - `leaky` — control: the same observer noise is fed back into state,
    `x = tanh(x + deposit + 0.5 * sigma * noise_t)`.
  - `sham` — observer reads pure noise `y = sigma * N(0,1)` (no signal).
  - Paired baseline: same seed, no observer at all.
- Metrics: true accuracy `sign(x)==x0`; estimated accuracy
  `sign(y_final)==x0`; denoised estimate from the D2 mirror average of
  `y_final` (mean of the 4 D2 transforms); estimated symmetry error
  (mean |y - fliplr(y)| / 2); state diff = mean |x_arm - x_baseline|
  paired by seed.

## Hypotheses (frozen bars)

- H1: Read-only state diff is **exactly 0.0** at every sigma, both seed sets.
- H2: Read-only true accuracy is **identical across all sigma** (paired),
  both seed sets — observer noise changes the reading, not the state.
- H3: Estimated accuracy degrades with noise: est_acc(sigma=1.0) is at
  least **0.05 below** est_acc(sigma=0), both seed sets.
- H4: D2 mirror-average denoising recovers reading accuracy at sigma=1.0:
  denoised est_acc at least **0.03 above** raw est_acc, both seed sets.
  (Disclosed in advance: denoised symmetry error will be 0 by
  construction — mirror averaging forces symmetry; that part is
  tautological and will not be claimed as a finding.)
- H5: Leaky control is detectable: state diff at sigma=1.0 **> 0.05** and
  leaky true accuracy **below** read-only true accuracy, both seed sets.
  This proves the H1 invariant test can actually fail.
- H6: Sham observer reads chance: est_acc at sigma=1.0 within
  **[0.47, 0.53]**, both seed sets.

## Honest limits declared in advance

- Read-only diff 0.0 is by construction (separate RNG, no write path);
  the value is the paired test plus the leaky control showing the test
  has teeth, not a discovery about nature.
- Aligned help carries the true pattern, so true accuracy saturates near
  the ceiling; estimated-accuracy degradation is measured against that
  saturated state.
- One regime, Gaussian noise only, zero external replication.
