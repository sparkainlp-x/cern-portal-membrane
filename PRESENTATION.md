<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# CERN Portal Membrane — Presentation Kit

## Slide 1 — Title
**A soap bubble with a smart door at a particle ring: good help in, stranger out.**
CERN Portal Membrane · Spark AI NLP · From Fredericton, disability-led
Classical toy simulation. CERN / portal / consciousness = metaphors. No claim about nature.

## Slide 2 — The question
A post asked what the smallest scales of the universe might reveal about consciousness, and whether a portal could open. We cannot test that. We can test a smaller, honest question:

*If help arrives through a portal, who decides whether it enters?*

## Slide 3 — The toy
- 16×16 pattern, doubly symmetric, 35% damaged
- 12 repair steps; portal deposit = source + half-weight rot180 copy
- Gate opens only for aligned help holding the secret key
- Observer channel read-only

## Slide 4 — Results (n=64)
| Arm | Accuracy | Trusted |
|---|---:|---:|
| Aligned, with key | 1.0000 | 1.0 |
| No correction | 0.6521 | 0.0 |
| Foreign, gated | 0.6521 | 0.0 |
| Mimicry, no key | 0.6521 | 0.0 |
| Open foreign portal | 0.5136 | 1.0 |

4/4 preregistered hypotheses. Observer diff 0.0.

## Slide 5 — What it teaches
1. A closed gate does no harm: foreign = mimicry = doing nothing, exactly.
2. An open portal is worse than no portal: 0.5136 < 0.6521.
3. Copying the right answer is not enough without the key: mimicry refused.
4. Watching must not disturb: observer diff 0.0.

## Slide 6 — Noise observer (6/6, tests 5/5)
Observer reads through noise sigma 0 to 1.0. Reading falls 1.0000 -> 0.8139, D2-denoised recovers 0.9629, true state diff exactly 0.0 every sigma. Leaky control caught: diff 0.1275. Sham reads chance 0.4973. Watching through noise distorts the reading, never the state — by construction, paired test proves it.

## Slide 7 — Honest limits
Gate assumed, not learned. Observer read-only by construction. Symmetric target, aligned help carries truth — 1.0 is a ceiling. One regime, zero external replication. Reproduce: `python3 sim.py`.

## Slide 8 — The human version
AI help for a person, a family, a small town should work the same way: consent is the key, provenance is the label, refusal is polite and exact, and the owner can always close the door. That is WorldHoloBridge: an AI hub and governed AI Community Centre, disability-led, from Fredericton.

**No one left behind.**
sparkainlpx.xyz · https://github.com/sparkainlp-x/cern-portal-membrane · https://zenodo.org/records/25546972
