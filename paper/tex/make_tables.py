"""Write the generated LaTeX tables of the Paper 3A manuscript from the result and data files.

    python paper/tex/make_tables.py           # (re)write every table file
    python paper/tex/make_tables.py --check   # exit 1 if a table file differs from what the sources give

build_ms.py gate G8 runs the check, so a table cannot go stale. Every number in a table comes from the
file named in its generator; the tables are \\input into si.tex and main.tex (G1 does not scan them, G8 does).
"""
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

# Source key prefix of data/dataset_summary.json -> DOI. Each DOI is checked against the repository's own
# Crossref check (data/primary_doi_check.csv, crossref_status ok) or, for ISODB sets, data/INVENTORY.md.
SRC_DOI = {
    "hanikel2019": "10.1021/acscentsci.9b00745",
    "taylor2012": "10.1021/ja306812r",
    "nguyen2020": "10.1021/jacs.9b13094",
    "nguyen2022": "10.1021/acscentsci.2c00398",
    "schweng2024": "10.1002/cssc.202301906",
    "rieth2017": "10.1021/acscentsci.7b00186",
    "rezk2012": "10.1016/j.ijheatmasstransfer.2012.07.068",
    "tan2021": "10.1038/s41467-021-27128-4",
    "cadiau2015": "10.1002/adma.201502418",
    "mgsu102": "10.1038/s41467-025-59551-2",
    "grunenberg2023": "10.1021/jacs.3c02572",
    "lin2006": "10.1021/ja060946u",
}
PROV = {"raster-digitised": "raster", "vector-digitised": "vector", "numeric": "numeric", "isodb-digitised": "ISODB"}


def check_dois():
    ok = {r["doi"].lower() for r in csv.DictReader(open(ROOT / "data/primary_doi_check.csv", encoding="utf-8"))
          if r["crossref_status"] == "ok"}
    inv = (ROOT / "data/INVENTORY.md").read_text(encoding="utf-8").lower()
    # ISODB file ids are the DOI without its slash (scripts/build_dataset.py src_isodb calls)
    isodb = (ROOT / "scripts/build_dataset.py").read_text(encoding="utf-8").lower()
    bad = [d for d in SRC_DOI.values()
           if d.lower() not in ok and d.lower() not in inv and d.lower().replace("/", "") + ".isotherm" not in isodb]
    if bad:
        raise SystemExit(f"DOIs not found in the repository's DOI checks: {bad}")


def tex_escape(s):
    return s.replace("_", r"\_").replace("&", r"\&")


# material names with chemical formulas, typeset with subscripts (other names print as written)
CHEM = {"Co2Cl2(BTDD)": r"Co\textsubscript{2}Cl\textsubscript{2}(BTDD)",
        "Zn2(bptc)": r"Zn\textsubscript{2}(bptc)",
        "COF-SO3H": r"COF-SO\textsubscript{3}H"}


def mat_name(key):
    """'Zn2(bptc) (Lin 2006) | lin2006_znbptc' -> typeset material name."""
    name = key.split("|")[0].strip().split(" (")[0]
    return CHEM.get(name, tex_escape(name))


def load_runs():
    rows = []
    for f in sorted((ROOT / "results").glob("confirmatory_runs.shard*.jsonl")):
        rows += [json.loads(x) for x in f.read_text(encoding="utf-8").splitlines() if x.strip()]
    return rows


def table_permaterial():
    """Per-material error ratios 10^d_m of P against each comparator (results/verdicts.json)."""
    vd = json.loads((ROOT / "results/verdicts.json").read_text(encoding="utf-8"))
    ds = json.loads((ROOT / "data/dataset_summary.json").read_text(encoding="utf-8"))
    cols = [("H1b", vd["H1"]["H1b"]), ("H1c", vd["H1"]["H1c"]), ("H1d", vd["H1"]["H1d"]),
            ("H1e", vd["H1"]["H1e"]), ("H1a", vd["descriptive"]["H1a"]),
            ("", vd["descriptive"]["D-Vnone"]), ("", vd["descriptive"]["D-Frel"])]
    runs = load_runs()
    ntrain = {}
    for r in runs:
        if r["cell"] == "P" and r["task"] in ("E-high", "E-low"):
            ntrain[r["material"]] = min(ntrain.get(r["material"], 99), len(r["train_T"]))
    mats = sorted(cols[0][1]["d_by_material"], key=lambda k: (ds[k]["class"], k.lower()))
    rows = []
    for m in mats:
        cells = [f"{10 ** c['d_by_material'][m]:.2f}" for _, c in cols]
        rows.append(" & ".join([mat_name(m), ds[m]["class"], str(ntrain[m])] + cells) + r" \\")
    hr = " & ".join([f"{c['R']:.2f}" for _, c in cols])
    head = (r"\begin{tabular}{llr" + "r" * len(cols) + "}\n" r"\toprule" "\n"
            r" & & & \multicolumn{" + str(len(cols)) + r"}{c}{$R_m = E_{\mathrm{P}}/E_X$} \\" "\n"
            r"\cmidrule(l){4-" + str(3 + len(cols)) + "}\n"
            r"Material & Class & $n_{\mathrm{train}}$ & " + " & ".join(
                (f"{h} " if h else "") + c["X"] + ("" if h in ("H1b", "H1c", "H1d", "H1e") else r"$^{\dagger}$")
                for h, c in cols) + r" \\" "\n" r"\midrule")
    return ("% written by paper/tex/make_tables.py from results/verdicts.json and the run shards; do not edit\n"
            + r"{\footnotesize\setlength{\tabcolsep}{1.6pt}" + "\n" + head + "\n" + "\n".join(rows) + "\n" + r"\midrule" + "\n"
            + r"Hodges--Lehmann $R$ & & & " + hr + r" \\" + "\n" + r"\bottomrule" + "\n" + r"\end{tabular}}" + "\n")


def table_h3():
    """Violating fits per model (results/verdicts.json, H3), with the pre-registered strict heat counts from the run
    records and their split by sign from the refits of the reported seeds (results/diag_summary.json)."""
    vd = json.loads((ROOT / "results/verdicts.json").read_text(encoding="utf-8"))["H3"]
    dg = json.loads((ROOT / "results/diag_summary.json").read_text(encoding="utf-8"))["cells"]
    runs = load_runs()
    order = ["P", "F-hard", "A-hard", "C1", "P-K", "V-pen", "V-none", "F-pen", "A-pen", "A-none", "F-rel", "F-none"]
    rows = []
    for c in order:
        v, a = vd["cells"][c], vd["cells_all_tasks"][c]
        lo, hi = v["wilson95"]
        g = [r for r in runs if r["cell"] == c and r["task"] in ("E-high", "E-low")]
        und = sum(r["violations"]["undefined_qst"] > 0 for r in g)
        rng = sum(r["violations"]["qst_out_of_range"] > 0 for r in g)
        neg = str(dg[c]["neg_any"]) if c in dg else "--"
        high = str(dg[c]["high_any"]) if c in dg else "--"
        rows.append(" & ".join([c, str(v["fits"]), str(v["violating_in_domain"]), f"{lo:.2f}--{hi:.2f}",
                                str(v["violating_extrapolated_band"]), str(v["violating_strict"]),
                                f"{a['violating_in_domain']}/{a['fits']}", v["class"], str(und), str(rng), neg,
                                high]) + r" \\")
    head = (r"\begin{tabular}{lrrlrrllrrrr}" "\n" r"\toprule" "\n"
            r" & & \multicolumn{6}{c}{Shape violations (H3)} & \multicolumn{4}{c}{Isosteric heat (fits with any point)} \\"
            "\n" r"\cmidrule(lr){3-8}\cmidrule(l){9-12}" "\n"
            r"Model & Fits & In domain & Wilson 95\% & Band & Strict & All tasks & Class & Undefined & Outside"
            r" 0--150 & $<0$ & $>150$ \\" "\n" r"\midrule")
    return ("% written by paper/tex/make_tables.py from results/verdicts.json, the run shards and "
            "results/diag_summary.json; do not edit\n"
            + r"{\footnotesize\setlength{\tabcolsep}{3pt}" + "\n" + head + "\n" + "\n".join(rows) + "\n"
            + r"\bottomrule" + "\n" + r"\end{tabular}}" + "\n")


CLASS_WORD = {"P_better": "P better", "X_better": "X better", "equivalent": "equivalent",
              "differ_small": "differ by less than 25\\,\\%", "differ_uncertain": "differ, size uncertain",
              "inconclusive": "inconclusive"}


def _g3(x):
    """Three significant digits; powers of ten above 1e4 (the state-matched DA/A-hard ratio)."""
    if x >= 1e4:
        m, e = f"{x:.1e}".split("e")
        return f"${m}" + "\\times10^{" + str(int(e)) + "}$"
    return f"{x:#.3g}".rstrip(".")


def table_h2():
    """The 15 isosteric-heat tests (results/verdicts.json, H2): the primary, loading-matched metric and the
    pre-registered secondary, state-matched one (PREREG 6.3a; reported since the 2026-11-16 review)."""
    vd = json.loads((ROOT / "results/verdicts.json").read_text(encoding="utf-8"))
    h2, h2s = vd["H2"], vd["H2_secondary_state_matched"]
    rows = []
    for fam in ("KS", "DA", "FG", "HS", "TC"):
        for X in ("V-pen", "A-hard", "F-none"):
            cols = [fam if X == "V-pen" else "", X]
            for src, with_fail in ((h2, True), (h2s, False)):
                r = src[f"H2-{fam}-{X}"]
                lo, hi = r["R_ci95"]
                word = f"{X} better" if r["class"] == "X_better" else CLASS_WORD[r["class"]]
                cols += [_g3(r["R"]), _g3(lo) + "--" + _g3(hi), f"{r['p_adj']:.3f}"]
                if with_fail:
                    cols.append(f"{r['failures']['P']}/{r['failures']['X']}")
                cols.append(word)
            rows.append(" & ".join(cols) + r" \\")
    head = (r"\begin{tabular}{llrlrllrlrl}" "\n" r"\toprule" "\n"
            r" & & \multicolumn{5}{c}{Loading-matched (primary)} & \multicolumn{4}{c}{State-matched (secondary)} \\"
            "\n" r"\cmidrule(lr){3-7}\cmidrule(lr){8-11}" "\n"
            r"Truth & $X$ & $R$ & 95\% interval & Holm $p$ & Failed P/$X$ & Verdict & $R$ & 95\% interval & Holm $p$"
            r" & Verdict \\" "\n" r"\midrule")
    return ("% written by paper/tex/make_tables.py from results/verdicts.json; do not edit\n"
            + r"{\footnotesize\setlength{\tabcolsep}{4pt}" + "\n" + head + "\n" + "\n".join(rows) + "\n" + r"\bottomrule" + "\n"
            + r"\end{tabular}}" + "\n")


SENS = [("rule5_v1", "coverage rule, first version"), ("rule5_v2", "coverage rule, second version"),
        ("rule5_none", "no coverage rule"), ("minpoints7", "7 points per isotherm"),
        ("co2cl2_s8", "Co\\textsubscript{2}Cl\\textsubscript{2}(BTDD) from its characteristic curves"),
        ("perturb_s1", "digitization shift, copy 1"), ("perturb_s2", "digitization shift, copy 2")]


def table_sens():
    """H1 verdicts on the pre-registered dataset variants (results/sensitivity_<name>.json)."""
    vd = json.loads((ROOT / "results/verdicts.json").read_text(encoding="utf-8"))
    rows = []

    def cells(h1):
        out = []
        for h in ("H1b", "H1c", "H1d", "H1e"):
            r = h1[h]
            lo, hi = r["R_ci95"]
            c = r["class"]
            tag = {"P_better": "P", "X_better": "X", "equivalent": "eq", "differ_small": "d<25",
                   "differ_uncertain": "d", "inconclusive": "inc"}[c]
            out.append(f"{r['R']:.2f} ({lo:.2f}--{hi:.2f}) {tag}")
        return out
    rows.append(" & ".join(["confirmatory set", str(vd["H1"]["H1b"]["n_materials"])] + cells(vd["H1"])) + r" \\")
    for name, label in SENS:
        s = json.loads((ROOT / f"results/sensitivity_{name}.json").read_text(encoding="utf-8"))
        rows.append(" & ".join([label, str(s["n_materials"])] + cells(s["H1"])) + r" \\")
    head = (r"\begin{tabular}{lrllll}" "\n" r"\toprule" "\n"
            r"Dataset & $n$ & H1b V-pen & H1c A-hard & H1d F-none & H1e C1 \\" "\n" r"\midrule")
    return ("% written by paper/tex/make_tables.py from results/verdicts.json and results/sensitivity_*.json; "
            "do not edit\n" + r"{\footnotesize\setlength{\tabcolsep}{3pt}" + "\n" + head + "\n" + "\n".join(rows)
            + "\n" + r"\bottomrule" + "\n" + r"\end{tabular}}" + "\n")


MODEL_ROWS = [  # cell, role, form, structural settings shown (keys of the tuned configuration)
    ("P", "confirmatory reference", "potential, van't Hoff", ("n_henry", "n_coop", "adam_steps")),
    ("V-pen", "H1b (primary)", "as P, constraints as penalty", ("n_henry", "n_coop", "lam", "adam_steps")),
    ("V-none", "descriptive", "as P, unconstrained", ("n_henry", "n_coop", "adam_steps")),
    ("A-hard", "H1c", "characteristic curve", ("n_terms", "adam_steps")),
    ("A-pen", "descriptive", "as A-hard, penalty", ("n_terms", "lam", "adam_steps")),
    ("A-none", "descriptive", "as A-hard, unconstrained", ("n_terms", "adam_steps")),
    ("F-none", "H1d", "network in $(s, 1/T)$", ("hidden", "depth", "l2", "adam_steps")),
    ("F-pen", "descriptive", "as F-none, penalty", ("hidden", "depth", "l2", "lam", "adam_steps")),
    ("F-hard", "H1a (descriptive)", "potential, network in $1/T$", ("n_henry", "n_coop", "hidden", "adam_steps")),
    ("C1", "H1e", "dual-site Sips, van't Hoff", ("adam_steps",)),
    ("F-rel", "descriptive", "network in $(\\ln p/p_{\\mathrm{sat}}, 1/T)$", ("hidden", "depth", "adam_steps")),
    ("P-K", "descriptive", "P with heat capacity", ("n_henry", "n_coop", "adam_steps")),
]
KEY_TEX = {"n_henry": "$n_{\\mathrm{H}}$", "n_coop": "$n_{\\mathrm{c}}$", "n_terms": "$n$", "hidden": "width",
           "depth": "depth", "l2": "$\\ell_2$", "lam": "$\\lambda$", "adam_steps": "Adam steps"}


def table_models():
    """Model cells, roles, tuned settings and parameter counts (results/model_configs_params.json, written
    from results/dev_best_configs.json by building each model)."""
    mc = json.loads((ROOT / "results/model_configs_params.json").read_text(encoding="utf-8"))
    rows = []
    for cell, role, form, keys in MODEL_ROWS:
        c = mc[cell]["config"]
        sets = ", ".join(f"{KEY_TEX[k]} {c[k]:g}" for k in keys)
        rows.append(" & ".join([cell, role, form, sets, str(mc[cell]["n_params"])]) + r" \\")
    head = (r"\begin{tabular}{lllll}" "\n" r"\toprule" "\n"
            r"Model & Role & Form & Tuned settings & Parameters \\" "\n" r"\midrule")
    return ("% written by paper/tex/make_tables.py from results/model_configs_params.json; do not edit\n"
            + r"{\footnotesize\setlength{\tabcolsep}{3pt}" + "\n" + head + "\n" + "\n".join(rows) + "\n"
            + r"\bottomrule" + "\n" + r"\end{tabular}}" + "\n")


def table_class():
    """MOF/COF split of the H1 comparisons, bootstrap intervals and the same-source check
    (results/verdicts.json, results/descriptive_extra.json)."""
    vd = json.loads((ROOT / "results/verdicts.json").read_text(encoding="utf-8"))
    dx = json.loads((ROOT / "results/descriptive_extra.json").read_text(encoding="utf-8"))
    rows = []
    for h in ("H1b", "H1c", "H1d", "H1e", "H1a"):
        r = vd["H1"][h] if h != "H1a" else vd["descriptive"]["H1a"]
        c = dx["by_class"][h]
        blo, bhi = r["R_ci95_bootstrap"]
        rows.append(" & ".join([h + (" (descriptive)" if h == "H1a" else ""), r["X"], f"{r['R']:.2f}",
                                f"{blo:.2f}--{bhi:.2f}", f"{c['MOF']['R']:.2f}", f"{c['COF']['R']:.2f}"]) + r" \\")
    s = dx["H1b_by_source"]
    head = (r"\begin{tabular}{llrlrr}" "\n" r"\toprule" "\n"
            r"Comparison & $X$ & $R$ & Bootstrap 95\% & $R$, MOFs ($n$ = " + str(dx["by_class"]["H1b"]["MOF"]["n"])
            + r") & $R$, COFs ($n$ = " + str(dx["by_class"]["H1b"]["COF"]["n"]) + r") \\" "\n" r"\midrule")
    foot = (r"\midrule" "\n" + f"H1b by source paper & V-pen & {s['R']:.2f} & exact {s['R_ci95'][0]:.2f}--"
            f"{s['R_ci95'][1]:.2f} & \\multicolumn{{2}}{{l}}{{{s['n']} sources}} \\\\" + "\n")
    return ("% written by paper/tex/make_tables.py from results/verdicts.json and results/descriptive_extra.json; "
            "do not edit\n" + r"{\small" + "\n" + head + "\n" + "\n".join(rows) + "\n" + foot + r"\bottomrule" + "\n"
            + r"\end{tabular}}" + "\n")


def table_seeds():
    """Seed spread of the held-out error per model (results/descriptive_seeds.json)."""
    sd = json.loads((ROOT / "results/descriptive_seeds.json").read_text(encoding="utf-8"))["seed_spread_E_tasks"]
    order = ["P", "V-pen", "V-none", "A-hard", "A-pen", "A-none", "C1", "F-hard", "F-pen", "F-none", "F-rel", "P-K"]
    rows = [" & ".join([c, str(sd[c]["records"]), f"{sd[c]['median_range_decades']:.2f}",
                        f"{sd[c]['max_range_decades']:.2f}", str(sd[c]["records_range_over_1_decade"]),
                        str(sd[c]["selected_was_best_heldout"]), str(sd[c]["selected_was_worst_heldout"])]) + r" \\"
            for c in order]
    head = (r"\begin{tabular}{lrrrrrr}" "\n" r"\toprule" "\n"
            r"Model & Fits & Median range & Largest range & Range above 1 & Selected best & Selected worst \\" "\n"
            r"\midrule")
    return ("% written by paper/tex/make_tables.py from results/descriptive_seeds.json; do not edit\n"
            + r"{\small" + "\n" + head + "\n" + "\n".join(rows) + "\n" + r"\bottomrule" + "\n"
            + r"\end{tabular}}" + "\n")


def table_dataset():
    ds = json.loads((ROOT / "data/dataset_summary.json").read_text(encoding="utf-8"))
    rows = []
    for key in sorted(ds, key=lambda k: (ds[k]["set"] != "confirmatory", ds[k]["class"], k.lower())):
        v = ds[key]
        src = key.split("|")[1].strip()
        prefix = src.split("_")[0]
        doi = SRC_DOI[prefix]
        T = v["temperatures_K"]
        prov = PROV.get(v["provenance"], v["provenance"])
        rows.append(" & ".join([
            mat_name(key), v["class"], "conf." if v["set"] == "confirmatory" else "dev.", prov,
            r"\ID{" + tex_escape(doi) + "}",
            f"{min(T):.2f}--{max(T):.2f}", str(len(T)),
            (f"{min(v['points_by_T'])}--{max(v['points_by_T'])}" if min(v['points_by_T']) != max(v['points_by_T']) else str(min(v['points_by_T']))),
            f"{v['rh_range'][0]:.3f}--{v['rh_range'][1]:.3f}", f"{v['q_ref_molkg']:.2f}"]) + r" \\")
    head = (r"\begin{tabular}{llllllrlll}" "\n" r"\toprule" "\n"
            r"Material & Class & Set & Data & Source DOI & $T$ range (K) & $n_T$ & Points per $T$ & $\pss$ range"
            r" & $\qref$ (mol\,kg$^{-1}$) \\" "\n" r"\midrule")
    return ("% written by paper/tex/make_tables.py from data/dataset_summary.json; do not edit\n"
            + r"{\scriptsize\setlength{\tabcolsep}{3pt}" + "\n" + head + "\n" + "\n".join(rows) + "\n"
            + r"\bottomrule" + "\n" + r"\end{tabular}}" + "\n")


def table_vpenw():
    """V-pen at heavier monotonicity weights, exploratory (ledger X-7; results/vpen_weight_summary.json, written by
    scripts/analyse_vpen_weight.py with the frozen analysis code)."""
    vw = json.loads((ROOT / "results/vpen_weight_summary.json").read_text(encoding="utf-8"))
    rows = []
    for r in vw["rows"]:
        m = r["weight"]["multiple_of_lambda"]
        mult = "1 (tuned)" if m == 1 else r"$10^{" + f"{round(__import__('math').log10(m))}" + "}$"
        lo, hi = r["R_ci95"]
        mono = str(r["fits_mono_term_nonzero"]) if "fits_mono_term_nonzero" in r else "--"
        devc = vw.get("development", {}).get("violating_in_domain_by_w_mono", {})
        if r["weight"]["source"] == "X-7":
            dv = str(devc.get(str(float(r["weight"]["w_mono"])), "--"))
        else:   # tuned weight: the pre-freeze development check
            dv = str(vw.get("development_tuned_weight_from_devcheck", {}).get("violating_in_domain", "--"))
        rows.append(" & ".join([mult, dv, f"{r['R']:.2f}", f"{lo:.2f}--{hi:.2f}", f"{r['p_unadjusted']:.2f}",
                                f"{r['n_material_P_better']}/{r['n_materials']}", str(r["violating_in_domain"]),
                                str(r["violating_extrapolated_band"]), str(r["violating_strict"]), mono]) + r" \\")
    head = (r"\setlength{\tabcolsep}{4pt}\begin{tabular}{lrrlrrrrrr}" "\n" r"\toprule" "\n"
            r"Weight / $\lambda$ & Dev. & $R$ & 95\% interval & $p$ & P better & In domain & Band & Strict"
            r" & Penalty $>0$ \\" "\n" r"\midrule")
    return ("% written by paper/tex/make_tables.py from results/vpen_weight_summary.json; do not edit\n"
            + r"{\small" + "\n" + head + "\n" + "\n".join(rows) + "\n" + r"\bottomrule" + "\n"
            + r"\end{tabular}}" + "\n")


def table_cells():
    """Every model over the extrapolation tasks, descriptive (ledger X-8 c; results/cell_summary.json, written by
    scripts/cell_summary.py with the frozen analysis code)."""
    cs = json.loads((ROOT / "results/cell_summary.json").read_text(encoding="utf-8"))["rows"]
    groups = [("Free in $1/T$", ("F-none", "F-pen", "F-hard")),
              ("van't Hoff per term", ("V-none", "V-pen", "P")),
              ("Characteristic curve", ("A-none", "A-pen", "A-hard")),
              ("Other comparators", ("F-rel", "C1")),
              ("Exploratory, after the verdicts", ("P-sign", "V-pen-heavy", "Isostere"))]
    label = {"V-pen-heavy": "V-pen, dev.-set weight", "Isostere": "isostere"}
    out = []
    for g, cells in groups:
        out.append(r"\multicolumn{6}{@{}l}{\textit{" + g + r"}} \\")
        for c in cells:
            if c not in cs:
                continue
            r = cs[c]
            if "R" in r:
                lo, hi = r["R_ci95"]
                rr = f"{r['R']:.2f} ({lo:.2f}--{hi:.2f})"
            else:
                rr = "reference"
            viol = str(r["violating_in_domain"]) if "violating_in_domain" in r else (
                f"({r['fold_above_tolerance']})" if "fold_above_tolerance" in r else "--")
            heat = str(r["heat_out_of_range"]) if "heat_out_of_range" in r else "--"
            und = str(r["heat_undefined"]) if "heat_undefined" in r else "--"
            out.append(" & ".join([r"\quad " + label.get(c, c), f"{r['median_E_pct']:.1f}", rr, viol, heat, und])
                       + r" \\")
    head = (r"\setlength{\tabcolsep}{4pt}\begin{tabular}{@{}lrlrrr@{}}" "\n" r"\toprule" "\n"
            r"Model & Median & $R$ (95\% & Violating & Heat out & Heat \\" "\n"
            r" & $E$ (\%) & interval) & fits & of range & undefined \\" "\n" r"\midrule")
    return ("% written by paper/tex/make_tables.py from results/cell_summary.json; do not edit\n"
            + r"{\small" + "\n" + head + "\n" + "\n".join(out) + "\n" + r"\bottomrule" + "\n"
            + r"\end{tabular}}" + "\n")


TABLES = {"tab_cells.tex": table_cells, "tab_vpenw.tex": table_vpenw, "tab_dataset.tex": table_dataset, "tab_permaterial.tex": table_permaterial,
          "tab_h3.tex": table_h3, "tab_seeds.tex": table_seeds,
          "tab_h2.tex": table_h2, "tab_sens.tex": table_sens,
          "tab_models.tex": table_models, "tab_class.tex": table_class}


def main():
    check_dois()
    check = "--check" in sys.argv
    stale = []
    for name, fn in TABLES.items():
        text = fn()
        p = HERE / name
        if check:
            if not p.exists() or p.read_text(encoding="utf-8").replace("\r\n", "\n") != text:
                stale.append(name)
        else:
            p.write_text(text, encoding="utf-8", newline="\n")
            print("wrote", p)
    if stale:
        print("STALE tables (rerun paper/tex/make_tables.py):", stale)
        sys.exit(1)


if __name__ == "__main__":
    main()
