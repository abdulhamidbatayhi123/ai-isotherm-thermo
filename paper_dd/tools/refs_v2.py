"""Reference lists of the Digital Discovery v2 sources (RSC style), in order of first citation in main_v2.tex / esi_v2.tex.

Existing keys are formatted exactly as in Phase 1 (refs_rsc.format_rsc from the audited refs_master.json and
crossref_cache.json of the repository at v1.1.7). NEW holds the entries added or corrected in v2; each was verified live
on 2026-11-28 (record source in VERIFIED; raw responses in the artifact refs_live_20261128.json).

    python tools/refs_v2.py <repo root at c5ce7e2>     # writes refs_main_v2.tex and refs_esi_v2.tex
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
sys.path.insert(0, HERE)

NEW = {
 "wu2016": "D. Wu, X. Guo, H. Sun and A. Navrotsky, \\textit{J. Phys. Chem. C}, \\textbf{2016}, \\textit{120}, 7562--7567, DOI: 10.1021/acs.jpcc.5b12239.",
 "kim2026apen": "Y.-W. Kim, J. Lee, C. Kang and Y.-C. Byun, \\textit{Appl. Energy}, \\textbf{2026}, \\textit{421}, 128220, DOI: 10.1016/j.apenergy.2026.128220.",
 "khan2025": "M. A. Khan and S. Mitra, \\textit{Int. Commun. Heat Mass Transfer}, \\textbf{2025}, \\textit{168}, 109443, DOI: 10.1016/j.icheatmasstransfer.2025.109443.",
 "pan1998": "H. Pan, J. A. Ritter and P. B. Balbuena, \\textit{Langmuir}, \\textbf{1998}, \\textit{14}, 6323--6327, DOI: 10.1021/la9803373.",
 "hodges1963": "J. L. Hodges and E. L. Lehmann, \\textit{Ann. Math. Stat.}, \\textbf{1963}, \\textit{34}, 598--611, DOI: 10.1214/aoms/1177704172.",
 "lakens2017": "D. Lakens, \\textit{Soc. Psychol. Personal. Sci.}, \\textbf{2017}, \\textit{8}, 355--362, DOI: 10.1177/1948550617697177.",
 "nosek2018": "B. A. Nosek, C. R. Ebersole, A. C. DeHaven and D. T. Mellor, \\textit{Proc. Natl. Acad. Sci. U. S. A.}, \\textbf{2018}, \\textit{115}, 2600--2606, DOI: 10.1073/pnas.1708274114.",
 "sanchezmedina2023": "E. I. Sanchez Medina, S. Linke, M. Stoll and K. Sundmacher, \\textit{Digital Discovery}, \\textbf{2023}, \\textit{2}, 781--798, DOI: 10.1039/d2dd00142j.",
 "haghpanah2023": "R. Haghpanah and D. Shade, \\textit{Ind. Eng. Chem. Res.}, \\textbf{2023}, \\textit{62}, 22141--22148, DOI: 10.1021/acs.iecr.3c02900.",
 "isothermnet2025": "E. Lin, Y. Zhong, G. Chen and S. Deng, \\textit{npj Comput. Mater.}, \\textbf{2025}, \\textit{11}, 225, DOI: 10.1038/s41524-025-01700-8.",
 "park2017": "J. Park, J. D. Howe and D. S. Sholl, \\textit{Chem. Mater.}, \\textbf{2017}, \\textit{29}, 10487--10495, DOI: 10.1021/acs.chemmater.7b04287.",
 "aif2026": "S. Ravichandran, J. D. Evans, D. W. Siderius, S. Kaskel, L. Vanduyfhuys and V. Van Speybroeck, \\textit{Digital Discovery}, \\textbf{2026}, \\textit{5}, 5157--5175, DOI: 10.1039/d6dd00699j.",
 "nooraiepour2026": "M. Nooraiepour, M. Masoudi, Z. Song and H. Hellevang, \\textit{ACS Omega}, \\textbf{2026}, \\textit{11}, 70917--70951, DOI: 10.1021/acsomega.6c08678.",
 "bering1972": "B. P. Bering, M. M. Dubinin and V. V. Serpinskii, \\textit{Bull. Acad. Sci. USSR, Div. Chem. Sci.}, \\textbf{1972}, \\textit{21}, 384--386, DOI: 10.1007/BF00857806.",
 "mondello2026": "A. Mondello, G. Barletta, L. Lavagna, M. Fasano, M. Pavese and E. Chiavazzo, High-throughput Bayesian optimization of cement-salt hydrates composites for seasonal thermochemical energy storage, \\textit{arXiv}, \\textbf{2026}, preprint, arXiv:2605.19494, DOI: 10.48550/arXiv.2605.19494.",
 "nooraiepour2026arxiv": "M. Nooraiepour, M. Masoudi, Z. Song and H. Hellevang, Physics-informed neural networks for predicting hydrogen sorption in geological formations: thermodynamically constrained deep learning integrating classical adsorption theory, \\textit{arXiv}, \\textbf{2026}, preprint, arXiv:2603.28328, DOI: 10.48550/arXiv.2603.28328.",
 "huan2026": "D. Huan, C. Gu, Y. Gu, B. Shen, R. Hou, J. Zhong, Y. Pan and W. Xing, \\textit{AIChE J.}, \\textbf{2026}, e70680, DOI: 10.1002/aic.70680.",
 "daw2020": "A. Daw, R. Q. Thomas, C. C. Carey, J. S. Read, A. P. Appling and A. Karpatne, Physics-guided architecture (PGA) of neural networks for quantifying uncertainty in lake temperature modeling, in \\textit{Proceedings of the 2020 SIAM International Conference on Data Mining}, SIAM, \\textbf{2020}, pp. 532--540, DOI: 10.1137/1.9781611976236.60.",
 "demsar2006": "J. Dem\\v{s}ar, \\textit{J. Mach. Learn. Res.}, \\textbf{2006}, \\textit{7}, 1--30.",
 "holm1979": "S. Holm, \\textit{Scand. J. Stat.}, \\textbf{1979}, \\textit{6}, 65--70.",
 "damour2022": "A. D'Amour, K. Heller, D. Moldovan, B. Adlam, B. Alipanahi, A. Beutel, C. Chen, J. Deaton, J. Eisenstein, M. D. Hoffman, F. Hormozdiari, N. Houlsby, S. Hou, G. Jerfel, A. Karthikesalingam, M. Lucic, Y. Ma, C. McLean, D. Mincu, A. Mitani, A. Montanari, Z. Nado, V. Natarajan, C. Nielson, T. F. Osborne, R. Raman, K. Ramasamy, R. Sayres, J. Schrouff, M. Seneviratne, S. Sequeira, H. Suresh, V. Veitch, M. Vladymyrov, X. Wang, K. Webster, S. Yadlowsky, T. Yun, X. Zhai and D. Sculley, \\textit{J. Mach. Learn. Res.}, \\textbf{2022}, \\textit{23}, 1--61, arXiv:2011.03395."
}

VERIFIED = {
 "wu2016": "Crossref (2027-01-02); accepted manuscript read at OSTI 2026-10-13 (research/lit_3a_calorimetry.md K04)",
 "kim2026apen": "Crossref + OpenAlex abstract",
 "daw2020": "Crossref + OpenAlex abstract",
 "khan2025": "Crossref; abstract via publisher-page/ResearchGate snippets (web search 2026-11-28)",
 "pan1998": "Crossref; abstract opening via pubs.acs.org snippet + OSTI secondary description (web search 2026-11-28)",
 "hodges1963": "Crossref + OpenAlex abstract",
 "lakens2017": "Crossref + abstract",
 "nosek2018": "Crossref + abstract",
 "sanchezmedina2023": "Crossref + abstract",
 "haghpanah2023": "Crossref + OpenAlex abstract",
 "isothermnet2025": "Crossref + OpenAlex abstract",
 "park2017": "Crossref + OpenAlex abstract",
 "aif2026": "Crossref + abstract",
 "demsar2006": "jmlr.org v7 listing + abstract page; OpenAlex",
 "holm1979": "OpenAlex (Scand. J. Stat. 6, 65-70; JSTOR 4615733; no Crossref DOI) + abstract",
 "damour2022": "jmlr.org v23 listing (226):1-61, 2022, 40 authors + abstract page; arXiv 2011.03395 (40 authors)",
 "nooraiepour2026": "Crossref (vol 11, pp 70917-70951) + abstract (metadata fix, REF_AUDIT_DD)",
 "bering1972": "Crossref + conclusions paragraph on the Springer page (2026-12-26 metadata; conclusions read earlier, research/lit_3a_classical.md C18)",
 "mondello2026": "arXiv HTML full text, Supplementary Section S4 (2026-12-26)",
 "nooraiepour2026arxiv": "arXiv HTML full text, passage on soft penalties (2026-12-26)",
 "huan2026": "Crossref (article e70680, no volume) (metadata fix, REF_AUDIT_DD)"
}


def _load(repo):
    import refs_acs as A
    A.HERE = os.path.join(repo, "paper", "tex")
    import refs_rsc
    master = json.load(open(os.path.join(repo, "paper", "tex", "refs_master.json"), encoding="utf-8"))["entries"]
    return refs_rsc, master, A.load_cache()


def master(repo=None):
    repo = repo or os.environ.get("P3A_REPO")
    m = json.load(open(os.path.join(repo, "paper", "tex", "refs_master.json"), encoding="utf-8"))["entries"]
    d = dict(m); d.update({k: v for k, v in NEW.items()})
    return d


def cite_order(path):
    body = open(path, encoding="utf-8").read()
    body = "\n".join(re.sub(r"(?<!\\)%.*", "", l) for l in body.splitlines())
    order = []
    for m in re.finditer(r"\\cite\{([^}]*)\}", body):
        for k in m.group(1).split(","):
            k = k.strip()
            if k and k not in order:
                order.append(k)
    return order


def write(repo):
    refs_rsc, m, cache = _load(repo)
    res = {}
    for tex, dst, head in (("main_v2.tex", "refs_main_v2.tex", "Notes and references"), ("esi_v2.tex", "refs_esi_v2.tex", "References")):
        order = cite_order(os.path.join(SRC, tex))
        lines = ["% written by tools/refs_v2.py (order of first citation in " + tex + "); RSC style; do not edit",
                 "\\renewcommand\\refname{" + head + "}", "\\begin{thebibliography}{99}"]
        missing = []
        for k in order:
            if k in NEW:
                s = NEW[k]
            elif k in m:
                s = refs_rsc.format_rsc(k, m[k], cache)
            else:
                missing.append(k); continue
            lines.append("\\bibitem{" + k + "} " + s)
        lines.append("\\end{thebibliography}")
        open(os.path.join(SRC, dst), "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
        res[dst] = (len(order), [k for k in order if k in NEW], missing)
        print(dst, len(order), "entries; new/corrected:", [k for k in order if k in NEW], "missing:", missing)
    return res


if __name__ == "__main__":
    r = write(os.path.abspath(sys.argv[1]))
    sys.exit(1 if any(v[2] for v in r.values()) else 0)
