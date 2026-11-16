"""Where in the H3 domain do the violations lie? (written 2026-11-16 after the verdicts, in answer to the
referee-panel review; correction ledger X-9). Post hoc and descriptive.

The frozen code places each penalty model's collocation points within 15 K of the TRAINING temperatures
(study.fit_cell passes the training T_min, T_max to penalty_fn), while the pre-registered H3 count scores
the domain within 15 K of ALL measured temperatures, the held-out one included (study.violation_counts).
On the held-out side the scored domain therefore extends past the penalized range by the distance of the
held-out temperature from the nearest training temperature.

For every E-high and E-low fit of the cells below, the selected seed (best_seed of the run record) is
refitted with the frozen code and configuration; the refit must reproduce the recorded E and the recorded
H3 flag. Each in-domain grid isotherm (fixed T of grid G) is then labelled "colloc" if T lies within 15 K
of the training temperatures and "strip" otherwise, and a violating fit is classified by whether any
"colloc" isotherm violates (drop above 0.02 q_ref, or a point below -0.02 q_ref, the H3 rule) or only
"strip" isotherms do. For the review's second point (heats above 150 kJ/mol near saturation) every fit also
records, over grid G, the number of points with an undefined, negative or above-150 kJ/mol heat and the
smallest loading q / q_ref at which a negative and an above-150 point occur (compare X-10).

    python scripts/domain_split.py [--shard k/K]   -> results/domain_split[.shard<k>].jsonl
"""
import json
import math
import sys
import time
from dataclasses import asdict
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from p3a import study, thermo, water  # noqa: E402
from run_dev import load_materials  # noqa: E402

CELLS = ("V-pen", "V-none", "F-pen", "A-pen", "F-none", "P")
TASKS = ("E-high", "E-low")


def records():
    out = {}
    for f in sorted((ROOT / "results").glob("confirmatory_runs.shard*.jsonl")):
        for line in f.read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                out[(r["cell"], r["material"], r["task"])] = r
    return out


def heat_loc(q, q_s, q_T, Tn, q_ref):
    with np.errstate(divide="ignore", invalid="ignore"):
        qst = -thermo.R * Tn**2 * q_T / q_s / 1e3
    undef = ~(np.isfinite(qst) & (q_s > 0))
    neg, high = ~undef & (qst < 0), ~undef & (qst > 150)
    lo = (lambda mask: float(np.min(q[mask]) / q_ref) if mask.any() else None)
    return {"heat_undef": int(undef.sum()), "heat_neg": int(neg.sum()), "heat_high": int(high.sum()),
            "min_qrel_neg": lo(neg), "min_qrel_high": lo(high)}


def split(model, m, train_T, tol=study.VIOL_TOL):
    s, T = study.dense_grid(m)
    q, q_s, q_T = thermo._derivatives(model, s, T)
    q, q_s, q_T = q.numpy(), q_s.detach().numpy(), q_T.detach().numpy()
    Tn, sn = T.numpy(), s.numpy()
    thr = tol * m.q_ref
    T_lo, T_hi = m.temps.min() - 15.0, m.temps.max() + 15.0
    c_lo, c_hi = float(np.min(train_T)) - 15.0, float(np.max(train_T)) + 15.0
    in_T = (Tn >= T_lo - 1e-9) & (Tn <= T_hi + 1e-9)
    in_s = sn <= water.ln_p_sat(T).numpy() + math.log(0.90) + 1e-12
    inside = in_T & in_s
    viol = {"colloc": [], "strip": []}
    for Tv in np.unique(Tn[inside]):
        idx = (Tn == Tv) & inside
        if idx.sum() < 2:
            continue
        qi = q[idx]
        drop = float(np.max(np.maximum.accumulate(qi) - qi))
        bad = drop > thr or bool((qi < -thr).any())
        zone = "colloc" if (c_lo - 1e-9 <= Tv <= c_hi + 1e-9) else "strip"
        if bad:
            viol[zone].append(float(Tv))
    return {**heat_loc(q, q_s, q_T, Tn, m.q_ref), "colloc_range_K": [c_lo, c_hi], "h3_range_K": [float(T_lo), float(T_hi)],
            "viol_T_colloc": viol["colloc"], "viol_T_strip": viol["strip"],
            "violates": bool(viol["colloc"] or viol["strip"]),
            "class": ("colloc" if viol["colloc"] else ("strip_only" if viol["strip"] else "none"))}


def main():
    torch.set_num_threads(1)
    k, K = (0, 1)
    if "--shard" in sys.argv:
        k, K = map(int, sys.argv[sys.argv.index("--shard") + 1].split("/"))
    best = json.loads((ROOT / "results/dev_best_configs.json").read_text())
    recs = records()
    mats = [m for i, m in enumerate(load_materials("confirmatory")) if i % K == k]
    log = ROOT / ("results/domain_split.jsonl" if K == 1 else f"results/domain_split.shard{k}.jsonl")
    done = set()
    if log.exists():
        done = {(r["cell"], r["material"], r["task"]) for r in map(json.loads, log.read_text().splitlines()) if r}
    for m in mats:
        tasks = study.tasks(m)
        for cell in CELLS:
            cfg = study.Config(**best[cell]["config"])
            for task in TASKS:
                if (cell, m.name, task) in done:
                    continue
                rec0 = recs[(cell, m.name, task)]
                assert asdict(cfg) == rec0["config"]
                train_T, T_out = tasks[task]
                t0 = time.time()
                seed = int(rec0["best_seed"])
                res = study.fit_cell(cell, cfg, m, train_T, seeds=(seed,))
                model = res[0].model
                E = study.error_E(model, m, T_out)
                v = study.violation_counts(model, m)
                out = {"cell": cell, "material": m.name, "task": task, "T_out": float(T_out),
                       "train_T": [float(t) for t in train_T], "seed": seed,
                       "E_refit": E, "E_record": rec0["E"], "E_rel_diff": abs(E - rec0["E"]) / rec0["E"],
                       "h3_refit": bool(study.violates(v, "in")),
                       "h3_record": bool(study.violates(rec0["violations"], "in")),
                       **split(model, m, train_T), "seconds": None}
                assert out["violates"] == out["h3_refit"], (cell, m.name, task)
                out["seconds"] = round(time.time() - t0, 1)
                with log.open("a") as f:
                    f.write(json.dumps(out) + "\n")
                print(cell, m.name, task, f"E rel {out['E_rel_diff']:.1e}", out["h3_record"], out["h3_refit"],
                      out["class"], f"{out['seconds']}s", flush=True)


if __name__ == "__main__":
    main()
