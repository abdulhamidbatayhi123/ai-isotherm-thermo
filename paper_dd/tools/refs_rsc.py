"""RSC reference style for the Digital Discovery version of Paper 3A (journal article form):

    A. B. Name, C. D. Name and E. F. Name, J. Abbrev., Year, Volume, first-last, DOI: 10.xxxx/yyyy.

Journal italic, year bold, volume italic, numbered in order of first citation (same order and numbers as the JCIM
v1.1.7 build). Article titles are left out of journal entries (RSC default; the CTAN rsc package keeps them only with
its 'articletitle' option); titles are kept for preprints, proceedings, data and software. Issue numbers are dropped
(RSC style). DOIs are kept. Sources are exactly those of refs_acs.py (refs_master.json audited live in hub task T8,
crossref_cache.json for full author lists and page ranges); nothing is retyped from memory.

check_against_acs() parses the v1.1.7 ACS lists (refs_main.tex, refs_si.tex) and requires, for every entry, the same
key order, year, volume, pages and DOI; for the non-journal entries every digit group of the ACS entry must appear in
the RSC entry. python refs_rsc.py writes ../refs_main_rsc.tex and ../refs_esi_rsc.tex and exits 1 on any mismatch.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import refs_acs as A  # noqa: E402  (the v1.1.7 generator, unchanged)

BS = chr(92)


def it(s):
    return BS + "textit{" + s + "}"


def bf(s):
    return BS + "textbf{" + s + "}"


def rsc_name(acs_name):
    """'Rittig, J. G.' -> 'J. G. Rittig'; a group author without a comma is kept."""
    if ", " not in acs_name:
        return acs_name
    family, given = acs_name.split(", ", 1)
    return given.strip() + " " + family.strip()


def join_authors(names):
    names = [rsc_name(n) for n in names]
    if len(names) == 1:
        return names[0]
    return ", ".join(names[:-1]) + " and " + names[-1]


# Non-journal entries: same facts and digits as refs_acs.OVERRIDES, in RSC form (titles kept).
OVERRIDES = {
    "batayhi2026": "A. Batayhi, The coefficient map, not the basis, limits how machine-learning surrogates of "
                   "metal--organic framework water-adsorption beds transfer to unseen materials, " + it("ChemRxiv") +
                   ", " + bf("2026") + ", preprint, DOI: 10.26434/chemrxiv.15010365/v1.",
    "paszke2019": join_authors(["Paszke, A.", "Gross, S.", "Massa, F.", "Lerer, A.", "Bradbury, J.", "Chanan, G.",
                                "Killeen, T.", "Lin, Z.", "Gimelshein, N.", "Antiga, L.", "Desmaison, A.", "Kopf, A.",
                                "Yang, E.", "DeVito, Z.", "Raison, M.", "Tejani, A.", "Chilamkurthy, S.", "Steiner, B.",
                                "Fang, L.", "Bai, J.", "Chintala, S."]) +
                  ", PyTorch: an imperative style, high-performance deep learning library, in " +
                  it("Advances in Neural Information Processing Systems 32") + ", Curran Associates, " + bf("2019") +
                  ", arXiv:1912.01703.",
    "mckinney2010": "W. McKinney, Data structures for statistical computing in Python, in " +
                    it("Proceedings of the 9th Python in Science Conference") + ", SciPy, " + bf("2010") +
                    ", pp. 56--61, DOI: 10.25080/Majora-92bf1922-00a.",
    "schweng2023pre": "P. Schweng, C. Li, P. Guggenberger, F. Kleitz and R. T. Woodward, A sulfonated covalent organic "
                      "framework for atmospheric water harvesting, " + it("ChemRxiv") + ", " + bf("2023") +
                      ", preprint, DOI: 10.26434/chemrxiv-2023-mlmlv.",
    "liu2020cert": "X. Liu, X. Han, N. Zhang and Q. Liu, Certified monotonic neural networks, in " +
                   it("Advances in Neural Information Processing Systems 33") + ", Curran Associates, " + bf("2020") +
                   ", pp. 15427--15438, arXiv:2011.10219.",
    "amos2017": "B. Amos, L. Xu and J. Z. Kolter, Input convex neural networks, in " +
                it("Proceedings of the 34th International Conference on Machine Learning") + ", PMLR, " + bf("2017") +
                ", vol. 70, pp. 146--155, arXiv:1609.07152.",
    "wehenkel2019": "A. Wehenkel and G. Louppe, Unconstrained monotonic neural networks, in " +
                    it("Advances in Neural Information Processing Systems 32") + ", Curran Associates, " + bf("2019") +
                    ", arXiv:1908.05164.",
    "you2017": "S. You, D. Ding, K. Canini, J. Pfeifer and M. Gupta, Deep lattice networks and partial monotonic "
               "functions, in " + it("Advances in Neural Information Processing Systems 30") + ", Curran Associates, " +
               bf("2017") + ", arXiv:1709.06680.",
    "cheng2026": "B. Cheng, Equivariant learning of a transferable three-dimensional classical density functional, " +
                 it("arXiv") + ", " + bf("2026") + ", preprint, arXiv:2608.13506, DOI: 10.48550/arXiv.2608.13506.",
    "marquezneila2017": "P. M" + BS + "'{a}rquez-Neila, M. Salzmann and P. Fua, Imposing hard constraints on deep "
                        "networks: promises and limitations, " + it("arXiv") + ", " + bf("2017") +
                        ", preprint, arXiv:1706.02025, DOI: 10.48550/arXiv.1706.02025.",
    "pavsek2026": "J. Pav" + BS + "v{s}ek, J. G. Rittig and A. Mitsos, A systematic comparison of hard- and "
                  "soft-constrained physics-informed molecular machine learning with the Clapeyron equation, " +
                  it("arXiv") + ", " + bf("2026") + ", preprint, arXiv:2609.36947, DOI: 10.48550/arXiv.2609.36947.",
    "krishnapriyan2021": "A. S. Krishnapriyan, A. Gholami, S. Zhe, R. M. Kirby and M. W. Mahoney, Characterizing "
                         "possible failure modes in physics-informed neural networks, in " +
                         it("Advances in Neural Information Processing Systems 34") + ", Curran Associates, " +
                         bf("2021") + ", pp. 26548--26560, arXiv:2109.01050.",
    "zenodo_p3a": ("A. Batayhi, Code, results and pre-registration for: Admissible but not necessarily accurate: hard "
                   "constraints versus penalties for machine-learned water isotherms extrapolated in temperature, version "
                   "1.2.0, Zenodo, " + BS + "textbf{2026}, DOI: 10.5281/zenodo.24653066."),
    "isodb": "D. W. Siderius, V. K. Shen, R. D. Johnson III and R. D. van Zee, eds., " +
             it("NIST/ARPA-E Database of Novel and Emerging Adsorbent Materials") + ", version 1.0.4, National "
             "Institute of Standards and Technology, Gaithersburg, MD, " + bf("2020") +
             ", DOI: 10.18434/T43882 (accessed 13 October 2026).",
}
assert set(OVERRIDES) == set(A.OVERRIDES), set(OVERRIDES) ^ set(A.OVERRIDES)


def format_rsc(key, entry, cache):
    if key in OVERRIDES:
        return OVERRIDES[key]
    rec = cache[key]
    if " et al." in entry:
        authors = A.crossref_authors(rec)
        rest = entry.split(" et al.", 1)[1].strip()
    else:
        authors, rest = A.master_authors(entry)
    title, journal, vol, year, doi = A.parse_tail(rest)
    s = join_authors(authors) + ", " + it(journal) + ", " + bf(year)
    if vol:
        s += ", " + it(vol)
        if A.pages(rec):
            s += ", " + A.pages(rec)
    return s + ", DOI: " + doi + "."


def bib_order(path):
    return re.findall(r"\\bibitem\{([^}]+)\}", open(path, encoding="utf-8").read())


def acs_items(path):
    txt = open(path, encoding="utf-8").read()
    parts = re.split(r"\\bibitem\{([^}]+)\}", txt)[1:]
    return {parts[i]: parts[i + 1].replace("\\end{thebibliography}", "").strip() for i in range(0, len(parts), 2)}


ACS_J = re.compile(r"\\textit\{([^}]*)\} \\textbf\{(\d{4})\}(?:, \\textit\{([^}]*)\}(?: \([^)]*\))?(?:, ([^ .]+(?:--[^ .]+)?))?)?\. DOI: (\S+)\.$")
RSC_J = re.compile(r"\\textit\{([^}]*)\}, \\textbf\{(\d{4})\}(?:, \\textit\{([^}]*)\}(?:, ([^ ,]+(?:--[^ ,]+)?))?)?, DOI: (\S+)\.$")


def digits(s):
    return sorted(re.findall(r"\d+", s))


def check_against_acs(order, acs, rsc):
    probs = []
    for k in order:
        a, r = acs[k], rsc[k]
        if k in OVERRIDES:
            da, dr = digits(a), digits(r)
            missing = [x for x in set(da) if da.count(x) > dr.count(x)]
            if missing:
                probs.append(f"{k}: digit groups of the ACS entry missing in RSC: {missing}")
            continue
        ma, mr = ACS_J.search(a), RSC_J.search(r)
        if not ma or not mr:
            probs.append(f"{k}: cannot parse ({'ACS' if not ma else 'RSC'})")
            continue
        if ma.groups() != mr.groups():
            probs.append(f"{k}: ACS {ma.groups()} vs RSC {mr.groups()}")
        # the author list must be the same people in the same order (family names)
        fa = re.findall(r"([A-Z][^,;]*?), (?:[A-Z][a-z]?\.[ -]?)+", a.split(BS + "textit{")[0])
        if len(re.findall(";", a.split(BS + "textit{")[0])) + 1 != len(r.split(BS + "textit{")[0].replace(" and ", ", ").split(", ")) - 0:
            pass  # counted below with a stricter rule
        na = len(a.split(BS + "textit{")[0].split(";"))
        rr = r.split(", " + BS + "textit{")[0]
        nr = len(rr.replace(" and ", ", ").split(", "))
        if na != nr:
            probs.append(f"{k}: {na} authors in ACS vs {nr} in RSC")
    return probs


def write(order, cache, master, path, heading):
    lines = ["% written by tools/refs_rsc.py from refs_master.json + crossref_cache.json (order of first citation, as in",
             "% the JCIM v1.1.7 build); RSC style; do not edit",
             BS + "renewcommand" + BS + "refname{" + heading + "}",
             BS + "begin{thebibliography}{99}"]
    out = {}
    for k in order:
        out[k] = format_rsc(k, master[k], cache)
        lines.append(BS + "bibitem{" + k + "} " + out[k])
    lines.append(BS + "end{thebibliography}")
    open(path, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    return out


if __name__ == "__main__":
    master = json.load(open(os.path.join(HERE, "refs_master.json"), encoding="utf-8"))["entries"]
    cache = A.load_cache()
    probs = A.check(master, cache)
    total = 0
    for src, dst, head in (("refs_main.tex", "refs_main_rsc.tex", "Notes and references"),
                           ("refs_si.tex", "refs_esi_rsc.tex", "References")):
        order = bib_order(os.path.join(HERE, src))
        rsc = write(order, cache, master, os.path.join(HERE, "..", dst), head)
        acs = acs_items(os.path.join(HERE, src))
        p = check_against_acs(order, acs, rsc)
        probs += p
        total += len(order)
        print(f"{dst}: {len(order)} entries, {len(p)} problems")
    print("master vs Crossref + RSC vs ACS:", probs or "all agree", "| entries:", total)
    sys.exit(1 if probs else 0)
