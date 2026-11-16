"""Does an exact, thermodynamically sound truth also leave 0..150 kJ/mol on grid G? (written 2026-11-16
after the verdicts, in answer to the referee-panel review; correction ledger X-10). Post hoc, descriptive.

PREREG 6.2 notes that the strict count of heats outside 0..150 kJ/mol "can be non-zero for P (near
saturation dq/ds becomes small)". For a term whose capacity falls with temperature, Qst = Q + R T^2 chi q /
(dq/ds) grows without bound as the isotherm saturates. This script fits the three synthetic truths of the
H2 benchmark that are of van't Hoff type (KS, HS, TC; scripts/run_synthetic_h2.py, frozen shapes and
parameters) to each confirmatory material, exactly as the H2 run does, and counts on grid G (and in the H3 domain) the points where the
truth's exact heat (automatic differentiation of the closed form) is undefined, negative or above
150 kJ/mol, with the smallest loading q / q_ref at which an out-of-range point occurs.
No model is fitted; it runs in about a minute.

    python scripts/truth_heat_range.py   -> results/truth_heat_range.json
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from p3a import study, thermo, water  # noqa: E402
from run_dev import load_materials  # noqa: E402
from run_synthetic_h2 import fit_truth, make_truth  # noqa: E402

# The van't Hoff-type truths (heat set by Q and, for TC, the capacity loss). DA and FG are left out: the DA
# closed form saturates exactly (dq/ds = 0 underflows far from the step) and the FG truth is defined only
# for w < 4 R T, which the grid's temperatures below T_min break.
FAMILIES = ("KS", "HS", "TC")


def main():
    rows = []
    for m in load_materials("confirmatory"):
        s, T = study.dense_grid(m)
        Tn, sn = T.numpy(), s.numpy()
        inside = ((Tn >= m.temps.min() - 15.0 - 1e-9) & (Tn <= m.temps.max() + 15.0 + 1e-9)
                  & (sn <= water.ln_p_sat(T).numpy() + math.log(0.90) + 1e-12))
        for fam in FAMILIES:
            p, rms = fit_truth(fam, m)
            q, q_s, q_T = thermo._derivatives(make_truth(fam, p), s, T)
            q, q_s, q_T = q.numpy(), q_s.detach().numpy(), q_T.detach().numpy()
            with np.errstate(divide="ignore", invalid="ignore"):
                qst = -thermo.R * Tn**2 * q_T / q_s / 1e3
            undef = ~(np.isfinite(qst) & (q_s > 0))
            neg = ~undef & (qst < 0)
            high = ~undef & (qst > 150)
            bad = undef | neg | high
            row = {"material": m.name, "family": fam, "fit_rms_rel": rms, "points": int(sn.size),
                   "undef": int(undef.sum()), "neg": int(neg.sum()), "high": int(high.sum()),
                   "undef_in": int((undef & inside).sum()), "neg_in": int((neg & inside).sum()),
                   "high_in": int((high & inside).sum()),
                   "frac_out": float(bad.mean()),
                   "min_qrel_out": (float(np.min(q[bad]) / m.q_ref) if bad.any() else None),
                   "max_qst_kJ": float(np.nanmax(np.where(undef, np.nan, qst)))}
            rows.append(row)
            print(fam, m.name, row["undef"], row["neg"], row["high"], row["min_qrel_out"], flush=True)
    summary = {}
    for fam in FAMILIES:
        r = [x for x in rows if x["family"] == fam]
        out = [x for x in r if x["undef"] + x["neg"] + x["high"] > 0]
        out_in = [x for x in r if x["undef_in"] + x["neg_in"] + x["high_in"] > 0]
        summary[fam] = {"n_materials": len(r), "n_out_of_range": len(out), "n_out_of_range_in_domain": len(out_in),
                        "n_negative": sum(x["neg"] > 0 for x in r),
                        "min_qrel_out": min((x["min_qrel_out"] for x in out), default=None),
                        "max_frac_out": max((x["frac_out"] for x in r), default=0.0)}
    (ROOT / "results/truth_heat_range.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=1))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
