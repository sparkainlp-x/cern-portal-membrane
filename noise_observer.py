# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Noise observer for the CERN portal membrane toy.

Classical toy simulation only. CERN / portal / consciousness are
metaphors; no claim about CERN, particle physics, portals, quantum
mechanics, consciousness, or nature.

Observer channel: y_t = x_t + sigma * N(0,1), separate RNG stream.
Read-only arm never writes state; leaky arm feeds the same noise back
as a control; sham arm reads pure noise. See prereg_noise_observer.md.
"""
import json
import os

import numpy as np

SIGMAS = [0.0, 0.1, 0.3, 0.6, 1.0]
SEED_SETS = {"A": 25122000, "B": 25123000}
N = 64


def _base(seed):
    """Damaged state and true target, identical to sim.py's aligned arm."""
    rng = np.random.default_rng(seed)
    n = 16
    x0 = np.sign(rng.normal(size=(n, n)))
    x0 = x0 + np.fliplr(x0) + np.flipud(x0) + np.rot90(x0, 2)
    x0 = np.sign(x0)
    x0[x0 == 0] = 1
    x = x0.copy()
    flip = rng.random((n, n)) < 0.35
    x[flip] *= -1
    x = x + 0.3 * rng.normal(size=(n, n))
    return x, x0


def _d2_average(y):
    return (y + np.fliplr(y) + np.flipud(y) + np.rot90(y, 2)) / 4.0


def run_one(seed, sigma, mode):
    """mode: 'none' (paired baseline), 'readonly', 'leaky', 'sham'."""
    x, x0 = _base(seed)
    obs_rng = np.random.default_rng(seed + 999983)  # separate stream
    y = x.copy()
    for _ in range(12):
        src = x0.copy()  # aligned help with key, gate open
        deposit = 0.35 * (src + 0.5 * np.rot90(src, 2))
        noise = obs_rng.normal(size=x.shape)
        if mode == "leaky":
            x = np.tanh(x + deposit + 0.5 * sigma * noise)
        else:
            x = np.tanh(x + deposit)
        if mode == "sham":
            y = sigma * noise
        elif mode in ("readonly", "leaky"):
            y = x + sigma * noise
    return {
        "x": x,
        "true_acc": float((np.sign(x) == x0).mean()),
        "est_acc": float((np.sign(y) == x0).mean()),
        "denoised_est_acc": float((np.sign(_d2_average(y)) == x0).mean()),
        "est_sym_error": float(np.abs(y - np.fliplr(y)).mean() / 2.0),
        "denoised_sym_error": float(
            np.abs(_d2_average(y) - np.fliplr(_d2_average(y))).mean() / 2.0
        ),
    }


def sweep(n=N, seed_sets=SEED_SETS):
    out = {}
    for label, base_seed in seed_sets.items():
        out[label] = {}
        baselines = [run_one(base_seed + i, 0.0, "none") for i in range(n)]
        for sigma in SIGMAS:
            row = {}
            for mode in ("readonly", "leaky", "sham"):
                runs = [run_one(base_seed + i, sigma, mode) for i in range(n)]
                row[mode] = {
                    "true_acc": round(float(np.mean([r["true_acc"] for r in runs])), 4),
                    "est_acc": round(float(np.mean([r["est_acc"] for r in runs])), 4),
                    "denoised_est_acc": round(
                        float(np.mean([r["denoised_est_acc"] for r in runs])), 4
                    ),
                    "est_sym_error": round(
                        float(np.mean([r["est_sym_error"] for r in runs])), 4
                    ),
                    "denoised_sym_error": round(
                        float(np.mean([r["denoised_sym_error"] for r in runs])), 4
                    ),
                    "state_diff": float(
                        np.mean(
                            [
                                np.abs(r["x"] - b["x"]).mean()
                                for r, b in zip(runs, baselines)
                            ]
                        )
                    ),
                }
            out[label][str(sigma)] = row
    return out


def score(res):
    checks = {}
    labels = list(res.keys())
    checks["H1_readonly_diff_exactly_0"] = all(
        res[l][str(s)]["readonly"]["state_diff"] == 0.0
        for l in labels
        for s in SIGMAS
    )
    checks["H2_true_acc_identical_across_sigma"] = all(
        len({res[l][str(s)]["readonly"]["true_acc"] for s in SIGMAS}) == 1
        for l in labels
    )
    checks["H3_est_acc_degrades_0.05"] = all(
        res[l]["1.0"]["readonly"]["est_acc"]
        <= res[l]["0.0"]["readonly"]["est_acc"] - 0.05
        for l in labels
    )
    checks["H4_denoised_recovers_0.03"] = all(
        res[l]["1.0"]["readonly"]["denoised_est_acc"]
        >= res[l]["1.0"]["readonly"]["est_acc"] + 0.03
        for l in labels
    )
    checks["H5_leaky_detectable"] = all(
        res[l]["1.0"]["leaky"]["state_diff"] > 0.05
        and res[l]["1.0"]["leaky"]["true_acc"]
        < res[l]["1.0"]["readonly"]["true_acc"]
        for l in labels
    )
    checks["H6_sham_chance"] = all(
        0.47 <= res[l]["1.0"]["sham"]["est_acc"] <= 0.53 for l in labels
    )
    passed = sum(checks.values())
    return checks, f"{passed}/{len(checks)}"


def main():
    res = sweep()
    checks, total = score(res)
    payload = {
        "prereg": "prereg_noise_observer.md",
        "sigmas": SIGMAS,
        "seed_sets": SEED_SETS,
        "n_per_arm": N,
        "results": res,
        "checks": checks,
        "score": total,
        "limits": (
            "Read-only diff 0.0 by construction (separate RNG, no write "
            "path); leaky control proves the test can fail. Denoised "
            "symmetry error 0 is tautological (mirror averaging). "
            "Aligned help carries the truth; true acc is a ceiling. "
            "Classical toy; CERN/portal/consciousness metaphors only."
        ),
    }
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "results_noise_observer.json"), "w") as f:
        f.write(json.dumps(payload, indent=2))
    # Merge into results.json, preserving the original portal results.
    main_path = os.path.join(here, "results.json")
    merged = {}
    if os.path.exists(main_path):
        with open(main_path) as f:
            merged = json.load(f)
    merged["noise_observer"] = payload
    with open(main_path, "w") as f:
        f.write(json.dumps(merged, indent=2))
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
