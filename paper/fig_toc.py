"""Table of Contents / abstract graphic for J. Chem. Inf. Model. (ACS TOC guidelines, updated 2024-02-28, read
2026-11-11): at most 3.25 x 1.75 in at final size, sans serif, 8 pt preferred and never below 6 pt, original, not
a figure from the text, the essence of the paper without specific results.

Schematic isotherms bound to the results: a framework pore with water; isotherms at training temperatures
(viridis, solid) and the prediction at a held-out temperature (dashed) for a model whose shape conditions are built in
(always rising) and for one trained with a penalty. The penalty curve's dip is scaled to the largest fall of a real
V-pen extrapolation (results/refit_diagnostics.shard*.jsonl, the fit of Figure 3c), and the violation counts under
the panels are read from results/verdicts.json (pre-registered H3 count; review of 2026-11-16: the TOC must not
exaggerate the dip and should carry the key finding).

  python paper/fig_toc.py [out_stem]     default: paper/figures/fig_toc
"""
import glob
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "paper"))
import figstyle as fs  # noqa: E402

import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, RegularPolygon  # noqa: E402

W_IN, H_IN = 3.25, 1.75
PT = 8.0          # labels (ACS: 8 pt preferred, >= 6 pt)
T_TRAIN = (288.0, 298.0, 308.0)
T_OUT = 323.0
VD = ROOT / "results" / "verdicts.json"
REFITS = sorted(glob.glob(str(ROOT / "results" / "refit_diagnostics.shard*.jsonl")))
NEW = fs.OI["vermilion"]   # held-out temperature; contrast with white about 3.9:1 (ACS: WCAG >= 3:1 for marks)


def step(x, T, dip=0.0):
    """A schematic water isotherm: a small Langmuir part plus a cooperative step that moves right as T rises."""
    x0 = 0.22 + 0.004 * (T - 288.0)
    q = 0.12 * x / (0.05 + x) + 0.80 / (1.0 + np.exp(-(x - x0) / 0.025))
    if dip:
        q = q - dip * np.exp(-((x - (x0 + 0.17)) / 0.06) ** 2)
    return q


def real_dip():
    """Largest fall of a V-pen held-out isotherm below its running maximum, as a fraction of that fit's largest uptake
    (p/p_sat <= 0.90), over the exact refits of the reported seeds (the fit drawn in Figure 3c)."""
    best = 0.0
    for f in REFITS:
        for line in open(f):
            if not line.strip():
                continue
            r = json.loads(line)
            if r["cell"] != "V-pen":
                continue
            x, q = np.array(r["curve"]["x"]), np.array(r["curve"]["q"])
            q = q[x <= 0.90]
            best = max(best, float(np.max(np.maximum.accumulate(q) - q) / np.max(q)))
    return best


def counts():
    h3 = json.load(open(VD))["H3"]["cells"]
    return {c: (h3[c]["violating_in_domain"], h3[c]["fits"]) for c in ("P", "V-pen")}


def pore(ax):
    ax.set_xlim(-1.32, 1.32)
    ax.set_ylim(-1.32, 1.32)
    ax.set_aspect("equal")
    ax.axis("off")
    for k in range(6):
        a = math.pi / 3 * k
        ax.add_patch(RegularPolygon((0.95 * math.cos(a), 0.95 * math.sin(a)), 6, radius=0.30,
                                    orientation=math.pi / 6, fc=fs.OI["light"], ec=fs.OI["dark"], lw=0.6))
    ax.add_patch(RegularPolygon((0, 0), 6, radius=0.62, orientation=math.pi / 6, fc="white", ec=fs.OI["dark"],
                                lw=0.8))
    rng = np.random.default_rng(3)
    for (x, y) in [(-0.25, 0.18), (0.2, 0.25), (0.02, -0.22), (-0.3, -0.18), (0.3, -0.12), (0.0, 0.05)]:
        x += 0.03 * rng.standard_normal()
        ax.add_patch(Circle((x, y), 0.085, fc=fs.OI["blue"], ec=fs.OI["dark"], lw=0.4))
        for s in (-1, 1):
            ax.add_patch(Circle((x + s * 0.085, y + 0.075), 0.042, fc="white", ec=fs.OI["dark"], lw=0.4))


def isotherms(ax, title, dip, note):
    x = np.linspace(0.0, 0.9, 400)
    for T in T_TRAIN:
        ax.plot(x, step(x, T), color=fs.temp_colour(T), lw=1.1)
    ax.plot(x, step(x, T_OUT, dip=dip), color=NEW, lw=1.3, ls=(0, (3, 1.6)))
    ax.set_xlim(0, 0.9)
    ax.set_ylim(0, 1.05)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel(r"$p/p_\mathrm{sat}$", fontsize=PT, labelpad=1.5)
    ax.set_title(title, fontsize=PT, loc="center", pad=2.5)
    ax.text(0.97, 0.30, note, transform=ax.transAxes, ha="right", va="bottom", fontsize=6.5, linespacing=1.1)


def main():
    stem = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "paper/figures/fig_toc")
    fs.apply()
    fig = plt.figure(figsize=(W_IN, H_IN))
    pore(fig.add_axes([0.01, 0.20, 0.28, 0.72]))
    fig.text(0.15, 0.02, "MOF or COF + water", ha="center", va="bottom", fontsize=7.0)
    a1 = fig.add_axes([0.38, 0.27, 0.28, 0.60])
    a2 = fig.add_axes([0.71, 0.27, 0.28, 0.60])
    n = counts()
    sat = float(step(np.array([0.9]), T_OUT)[0])
    nl = chr(10)
    isotherms(a1, "shape built in", 0.0, f"shape violations{nl}{n['P'][0]} of {n['P'][1]} fits")
    isotherms(a2, "shape as penalty", real_dip() * sat, f"shape violations{nl}{n['V-pen'][0]} of {n['V-pen'][1]} fits")
    a1.set_ylabel("uptake", fontsize=PT, labelpad=1.5)
    from matplotlib.lines import Line2D
    hs = [Line2D([], [], color=fs.temp_colour(T_TRAIN[1]), lw=1.1),
          Line2D([], [], color=NEW, lw=1.3, ls=(0, (3, 1.6)))]
    fig.legend(hs, ["training T", "new T (schematic)"], loc="lower center", bbox_to_anchor=(0.685, -0.015),
               ncol=2, fontsize=7.0, handlelength=2.0, columnspacing=1.2, borderaxespad=0.0)
    print(fs.save(fig, stem, inputs=[str(VD)] + REFITS))


if __name__ == "__main__":
    main()
