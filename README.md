<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# CERN Portal Membrane

A soap bubble with a smart door at a particle ring: good help in, stranger out.

Classical toy simulation of a gated "portal" deposit: aligned help with the secret key repairs a damaged symmetric pattern, foreign and mimicry help without the key are refused, an open portal hurts, and the observer channel is read-only. **CERN, portal, and consciousness are metaphors only. This is not a claim about CERN, particle physics, portals, quantum mechanics, consciousness, or nature.**

## Results (measured, n=64, seeds 25121000+i)

| Arm | Accuracy | Trusted |
|---|---:|---:|
| Aligned, with key | 1.0000 | 1.0 |
| No correction | 0.6521 | 0.0 |
| Foreign, gated | 0.6521 | 0.0 |
| Mimicry, no key | 0.6521 | 0.0 |
| Open foreign portal | 0.5136 | 1.0 |
| Observer diff | 0.0 | — |

Score: **4/4** preregistered hypotheses (see `prereg.md`). Foreign and mimicry arms equal no-correction exactly: fail closed, do no harm. Opening the portal to foreign help drops accuracy below doing nothing.


## Metric definitions, failure semantics, scope

- **`acc` is accuracy, nothing else:** fraction of 256 sites whose final
  sign matches the target, averaged over seeds. Open-portal **0.5136 is
  accuracy** (chance ~0.50, no-correction 0.6521) — not a coupling ratio,
  transmittance, entropy budget, or gate weight. An open foreign portal
  performs worse than doing nothing.
- **`trusted`:** fraction of 12 steps the gate was open. Foreign and
  mimicry `trusted = 0.0` is a **hard fail-closed invariant**: any value
  above 0 is an alert/failure, enforced by `sim.check_fail_closed()`
  raising `AssertionError` with no tolerance. It is not a soft count.
- **`observer_diff` / `state_diff`:** mean absolute difference over the
  **full 16x16 state**, paired same-seed runs with vs without observer.
  Not a full-state hash and not projected observables only. Read-only
  diff must be exactly 0.0; the leaky control (0.1275 at sigma=1.0)
  proves the test detects mutation.
- **Scope:** classical toy only; CERN/portal/consciousness are metaphors.
  The bounded-interface lesson is an architecture analogy, not a claim
  about physical or institutional systems or live infrastructure.
- Checklist (executable): `GATE_METRICS_CHECKLIST.md` +
  `test_gate_metrics.py`.

## Noise observer (measured, n=64/arm, seed sets A 25122000+i / B 25123000+i)

The observer channel now reads through noise: `y_t = x_t + sigma * N(0,1)`
from a separate RNG stream, every step. Prereg frozen in
`prereg_noise_observer.md` before code. Score: **6/6**.

Read-only arm, seed set A (B replicates within 0.002 on every row):

| Sigma | True acc | Est. acc (raw read) | Est. acc (D2-denoised) | Est. sym. error | State diff vs no observer |
|---:|---:|---:|---:|---:|---:|
| 0.0 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 0.0 |
| 0.1 | 1.0000 | 1.0000 | 1.0000 | 0.0564 | 0.0 |
| 0.3 | 1.0000 | 0.9990 | 1.0000 | 0.1693 | 0.0 |
| 0.6 | 1.0000 | 0.9327 | 0.9978 | 0.3386 | 0.0 |
| 1.0 | 1.0000 | 0.8139 | 0.9629 | 0.5643 | 0.0 |

- Observer noise changes the **reading**, never the state: true accuracy
  is identical at every sigma and the paired state diff is exactly 0.0.
- The reading degrades honestly: at sigma=1.0 the raw estimate drops to
  0.8139 (B: 0.8149) and estimated symmetry error inflates to 0.5643
  while the true state is unchanged. A noisy observer can make a healthy
  system *look* broken.
- D2 mirror-average denoising recovers the reading to 0.9629 (B: 0.9648)
  at sigma=1.0.
- **Leaky control** (same noise fed back into state): state diff 0.1275
  at sigma=1.0 (B: 0.1269), true accuracy drops to 0.9914 (B: 0.9917).
  The invariant test can fail — and catches it when it does.
- **Sham observer** (pure noise, no signal): estimated accuracy 0.4973
  (B: 0.5037) at sigma=1.0 — chance, as it must be. (At sigma=0 the sham
  reading is identically zero, a degenerate arm, not a result.)

## Honest limits — read this before citing

- The gate is **assumed, not learned**: in `sim.py` the trusted flag is set by arm (key present = open, no key = closed). This toy measures what a perfect secret-key gate would protect, not a gate that discovers trust by itself. The learned/rotating-key version lives in Infinity Membrane v4.3.
- Observer diff 0.0 is **by construction**: the observer channel is read-only, uses a separate RNG stream, and never writes state. The value is the paired test plus the leaky control proving the test has teeth — not a discovery.
- Denoised symmetry error 0.0 is **tautological**: mirror averaging forces symmetry. Only the denoised *accuracy* recovery is a measured result.
- Noise-observer true accuracy saturates at 1.0 because aligned help carries the true pattern; reading degradation is measured against that ceiling. Gaussian noise, one regime only.
- The target pattern is doubly symmetric (D2) by construction, and aligned help carries the true pattern — accuracy 1.0 is a ceiling check, not a discovery.
- One regime only: 16×16 grid, 35% sign damage, 12 steps, tanh update, portal = rot180 distant-site deposit at half weight.
- Zero external replication. Reproduce it yourself; that is the point.

## Mechanism in one paragraph

A 16×16 sign pattern is made doubly symmetric, damaged by flipping 35% of signs plus noise, then repaired over 12 steps. Each step deposits `0.35 · (source + 0.5 · rot180(source))` through a tanh, multiplied by the gate. Gate open only for aligned help holding the key. Foreign help, and mimicry help that copies the true pattern but holds no key, deposit exactly nothing.

## Run it

```bash
python3 sim.py              # portal gate results
python3 noise_observer.py   # noise-observer sweep (merges into results.json)
python3 -m unittest test_noise_observer test_gate_metrics -v
```

Requires NumPy. Run in that order: `sim.py` rewrites `results.json`,
then `noise_observer.py` merges its sweep in and also writes
`results_noise_observer.json`.

## Files

- `sim.py` — portal gate simulation (AGPL-3.0-only)
- `noise_observer.py` — sigma sweep, read-only / leaky / sham arms
- `test_noise_observer.py` — 5 unit tests
- `test_gate_metrics.py` / `GATE_METRICS_CHECKLIST.md` — metric definitions, fail-closed alert, scope checklist
- `prereg.md` / `prereg_noise_observer.md` — hypotheses frozen before each run
- `results.json` — measured output (portal + merged noise observer)
- `results_noise_observer.json` — noise-observer sweep alone
- `PRESENTATION.md` / `PRESENTATION.pdf` — presentation kit
- `POSTER.md` — poster text
- `LINKEDIN.md` — copy-ready post (Jean approves exact text before posting)

## Why

From Fredericton, disability-led, Spark AI NLP builds light between humans: AI help that enters only with consent, provenance, and a key the owner holds — and refuses, politely, otherwise. No one left behind.

sparkainlpx.xyz · GitHub: https://github.com/sparkainlp-x/cern-portal-membrane · Matrix: https://zenodo.org/records/25546972

## Licence

AGPL-3.0-only. Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP).

Video (local kit, not in repo — binary): membrane collision 9:16 animation, gate opens aligned / foreign blocked, Sparky blue heart.
