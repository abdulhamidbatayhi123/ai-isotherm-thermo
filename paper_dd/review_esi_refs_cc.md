# Adversarial check: ESI, new references, statements, cover letter (Paper 3A, Digital Discovery v2)

Checked 2026-11-29 on branch dd-v2 (HEAD 845919f) against v1.1.7 (c5ce7e2): paper_dd/esi_v2.tex vs paper/tex/si.tex
and main.tex; refs_main_v2.tex / refs_esi_v2.tex vs refs_main.tex / refs_si.tex; the statements at the end of
paper_dd/main_v2.tex; paper_dd/cover_letter/cover_letter_v2.tex. Live sources: Crossref API, OpenAlex API, JMLR pages,
Zenodo API, the RSC Digital Discovery author-guidelines and journal pages (read in the built-in browser). No e-mail
address was sent in any request. Numbers inside \V{}/\W{} were not re-checked. The checker changed no file except this one.

Classes: MUST = wrong or unsupported as written, or breaks a live journal rule; SHOULD = lost qualifier, ambiguity a
referee would catch, or support not verifiable; STYLE = format and consistency.

---

## MUST

### M1. ESI Note S6, seed range: the qualifier was dropped and P-K now contradicts the sentence; the upper bound is garbled
- esi_v2.tex l.455-457: "The median seed range was \V{seed_vh_lo}{0.01} to \V{seed_vh_hi}{0.13} decades for the van't Hoff
  and characteristic-curve models other than P and from \V{seed_f_lo}{0.18} decades for the free networks (Table~S4)."
- v1.1.7 main.tex l.471 said "for the other models fitted to every material with a van't Hoff or characteristic-curve
  structure, and 0.18 to 0.67 for the free networks". Dropping "fitted to every material" brings in P-K, a van't Hoff
  model whose median range is 0.34 (tab_seeds.tex: `P-K & 2 & 0.34 & ...`), outside 0.01-0.13. "from 0.18 decades" has
  lost its upper bound.
- Replacement: "The median seed range was \V{seed_vh_lo}{0.01} to \V{seed_vh_hi}{0.13} decades for the other models
  with a van't Hoff or characteristic-curve structure fitted to every material (P-K, fitted to Mg-SU-102 alone, is in
  Table~S4) and \V{seed_f_lo}{0.18} to \V{seed_f_hi}{0.67} decades for the free networks (Table~S4)."

### M2. Data availability: the archived build does not check the text of this article, and the DD sources are not public
- main_v2.tex l.929-931: "a manuscript build (paper/tex/build\_ms.py and make\_tables.py) that regenerates every table and
  checks every number in the text against its source file".
- At c5ce7e2 the build's own docstring is "Build and check the Paper 3A manuscript (paper/tex/main.tex) and its
  Supplementary Information (paper/tex/si.tex)". The text submitted to Digital Discovery is paper_dd/main_v2.tex and
  esi_v2.tex, checked by paper_dd/tools/gate_v2.py, which exists only on the local branch dd-v2. `git ls-remote --heads
  origin` lists only `main`, and Zenodo 24448979 holds only ai-isotherm-thermo-c5ce7e2.zip. As written, the statement is
  wrong for this article, and a data reviewer cannot rerun the check on the text they were given.
- Fix (preferred): push dd-v2 (or merge it), tag a release (for example v1.2.0) holding paper_dd/ and its gate, archive
  it on Zenodo, and cite that version DOI here, in zenodo_p3a and in the cover letter. Keep 24448979 as "the version
  used for every result".
- Replacement if a new archive is made: "... and archived on Zenodo: version~1.1.7, used for every result in this
  article, DOI: 10.5281/zenodo.24448979; version~<v>, which adds this article's sources and the build that checks
  every number in them, DOI: <new DOI>; all versions, including the latest, DOI: 10.5281/zenodo.24120764. ... a
  manuscript build (paper/tex/build\_ms.py and paper/tex/make\_tables.py for the tables; paper\_dd/tools/gate\_v2.py for
  this article's text) that regenerates every table and checks every number in the text against its source file ..."
- Replacement if no new archive is made: "... and a manuscript build (paper/tex/build\_ms.py and
  paper/tex/make\_tables.py) that regenerates every table from the archived run records and checks every number of the
  earlier version of this text, which is in the same archive, against its source file, without refitting; ..."

### M3. main_v2.tex l.497 contradicts the newly cited khan2025
- l.497: "For MOF-801, the only material our search found with multi-temperature water isotherms and a calorimetric
  water heat". l.817-819 now cites "simultaneous calorimetric and uptake measurements of water on MIL-101(Cr)
  [khan2025]". The project's own note (research/lit_3a_calorimetry.md, K06) records that study as in-situ calorimetry
  with isotherms at 298-338 K. Our search therefore found a second such material. The v1.1.7 wording ("the one material
  with multi-temperature isotherms and a calorimetric water heat") was scoped to the data set. The DD rewrite
  generalized it to "our search found".
- Replacement: "For MOF-801, the only material in our data sets with multi-temperature water isotherms and a
  calorimetric water heat (...)".

### M4. Representative open dataset: the DAS does not show it "enables similar conclusions" (live DD rule)
- Live rule (rsc.org Digital Discovery author guidelines, Data Sharing): "If there are restrictions on the data
  utilized in the research, a representative dataset that enables similar conclusions to those demonstrated in the
  manuscript must be made publicly available."
- main_v2.tex l.934-937 calls the CC BY subset (six confirmatory and one development material, 496 points)
  "Representative open dataset". Nothing in the repository runs the analysis on that subset: only
  scripts/export_open_data.py touches isotherms_open.csv. The data reviewer may ask whether these seven materials
  support the conclusions. The subset contains no MOF, because all six open confirmatory materials are COFs (data/open/README.md).
- Fix (preferred): run the frozen pipeline on the open subset as a descriptive check, report it in the ESI and cite it
  here. Otherwise rest the claim on the regeneration route.
- Replacement without new runs: "\emph{Open data and the route to the rest.} The isotherm data are third-party data
  ... The point lists of the six confirmatory materials (all COFs) and the one development material whose sources are
  published under CC BY 4.0 are in the repository and archive (...), and every model fit, violation count and heat test
  of this article can be run on them with the archived code. Of the remaining materials, \W{free_conf_word}{six}
  confirmatory and \W{free_dev_word}{three} development materials can be regenerated by the repository's scripts from
  freely available sources, so \V{}{12} of the 13 confirmatory materials are reproducible without a subscription; ...".
  Bind the 12 to a macro, or write "all but one".

---

## SHOULD

### S1. X-5: the reason it is post hoc was dropped twice
- v1.1.7 main.tex l.909: "X-5: the reporting of the pre-registered heat-range count, which an earlier internal draft
  left out;". esi_v2.tex l.384 keeps only "X-5: the reporting of the pre-registered heat-range count;".
- v1.1.7 si.tex Table S3 caption: "Isosteric heat (pre-registered strict counts, reported after ledger X-5)". esi_v2.tex
  l.88-89 has "Isosteric heat (pre-registered strict counts):".
- Replacements: "\item X-5: the reporting of the pre-registered heat-range count, which an earlier internal draft left
  out;" and "Isosteric heat (pre-registered strict counts, reported after ledger X-5): ...".

### S2. Note S5, X-8: "the main text's model table" now points to the wrong table
- esi_v2.tex l.392: "the summary of every model in the main text's model table". In main_v2 the models table is Table 1
  (tab:models, "Models and labels"). The X-8 summary is Table 2 (tab:cells, "Every model over the extrapolation fits").
- Replacement: "and the summary of every model over the extrapolation fits (Table~2 of the main text), added at a
  further internal review;".

### S3. Note S5 intro: the post hoc labels are no longer all in the main text
- esi_v2.tex l.375-376: "(the main text labels each as post hoc where it is reported)". Most X items are now reported
  only in Note S6 (X-8 heats, X-9 locations, X-10, X-6 comparisons).
- Replacement: "(each is labelled post hoc where it is reported, in the main text or in Note~S\snote{6})".

### S4. Note S1, FLAT: the gloss of "often" is looser than the rule
- esi_v2.tex l.177-178: "violated the shape conditions in at least \V{h3_thr_pct}{20}\% of fits (``often'')". The word
  needs the lower Wilson bound at or above 20% (main_v2 l.826-827; scripts/analyse.py h3_words). A point rate of 20%
  is not enough.
- Replacement: "violated the shape conditions ``often'' (lower Wilson bound of the rate at least \V{h3_thr_pct}{20}\%)".

### S5. khan2025: support of the citing sentence could not be verified
- Crossref metadata match: M. A. Khan, S. Mitra, Int. Commun. Heat Mass Transfer, 2025, 168, 109443. No abstract is
  available in Crossref, OpenAlex or Semantic Scholar, and ScienceDirect returned 403. The project note
  (research/lit_3a_calorimetry.md K06) says "SEEN-ONLY", from a search snippet. The citing sentence (main_v2 l.817-819),
  "found one of the tested isotherm equations consistent with both", matches that snippet but has not been read on the
  source. Queue the full-text or abstract read for Claude Science or the user's library access before submission.
  Until then, the safe wording is: "Outside the data set, simultaneous calorimetric and uptake measurements of water on
  MIL-101(Cr) were used to test which isotherm equation is consistent with both\cite{khan2025}." The paper's title
  supports this wording.

### S6. lakens2017: "requires" overstates the source
- main_v2 l.874: "fixed in advance, as equivalence testing requires\cite{lakens2017}". The abstract says the bounds are
  "specified based on the smallest effect size of interest" and gives "recommendations to prespecify equivalence
  bounds". That is a recommendation, not a requirement.
- Replacement: "fixed in advance, as recommended for equivalence tests\cite{lakens2017} and for method comparisons\cite{ash2025}."

### S7. The archive's title differs from the article title
- Zenodo 24448979 (API, read live): title "Code, results and pre-registration for: Hard Constraints or Penalties?
  Temperature Extrapolation of MOF and COF Water Isotherms". zenodo_p3a quotes this correctly, but the article and ESI
  are now titled "Admissible but not necessarily accurate: ...". A reader matching the article to the archive sees two
  titles. Fix this in the new version under M2: put the new title on the record, or add a related-identifier note.

---

## STYLE

- T1. esi_v2.tex l.2 (comment): "Text and numbers as submitted" is false, because the H3-domain wording, the FLAT
  gloss, Note S3's method paragraph and Notes S5-S7 changed or were added. Replace with "Numbers as in v1.1.7; text
  revised for Digital Discovery (see tools/edits_v2_log.txt)."
- T2. esi_v2.tex l.443-445, an elliptical sentence: "Of the violating fits, zero of V-pen's violated only beyond the
  penalized range, and only one fit of F-pen, one of A-pen and one of F-none." Replacement: "Of the violating fits,
  \W{x9_vp_strip}{zero} of V-pen's and none of V-none's violated only beyond the penalized range; only
  \W{x9_fp_strip}{one} fit of F-pen, \W{x9_ap_strip}{one} of A-pen and \W{x9_fn_strip}{one} of F-none did." main_v2 l.330
  gives V-none 8 of 8 inside.
- T3. Table S3 caption l.88 "(often, some, none; ...)" and main_v2 l.828 "fewer than 20% when the upper bound is below
  it" leave the fourth word of the pre-registered table unnamed. scripts/analyse.py l.219 uses "rare". Replacement in
  main_v2: "`rare', fewer than \V{h3_thr_pct}{20}\% (upper bound below it)". Caption: "Class, the pre-registered word
  (none, rare, some, often; Methods, Admissibility; `rare' did not occur)".
- T4. DAS l.930: "(paper/tex/build\_ms.py and make\_tables.py)" should be "(paper/tex/build\_ms.py and
  paper/tex/make\_tables.py)". make_tables.py is not at the repository root.
- T5. RSC reference style (live guidelines):
  - damour2022 "\textit{J. Mach. Learn. Res.}, \textbf{2022}, \textit{23}, 226" should be "..., \textit{23}, 1--61"
    (JMLR page, read live: paper 226, pp. 1-61). Or write "23(226), 1--61".
  - RSC's arXiv and ChemRxiv examples carry no article title ("D. Carrascal, L. Fernandez and J. Ferrer, arXiv, 2009,
    preprint, arXiv:0904.1138, https://doi.org/10.48550/arXiv.0904.1138"). marquezneila2017, cheng2026, pavsek2026,
    batayhi2026 and schweng2023pre carry titles, while the journal entries do not. Drop the titles from preprints or
    keep them throughout. RSC also asks for the ChemRxiv DOI "including version number": schweng2023pre
    (10.26434/chemrxiv-2023-mlmlv) has none.
  - Conference proceedings are to be "cited like a book (... Publisher, Publisher Location, year)". The NeurIPS, ICML
    and SIAM entries give a publisher and no location. Add a location (for example "Curran Associates, Red Hook, NY") or accept.
  - Data citations: RSC form "[creators], [repository: deposition], [year], [DOI]", for example "T. Jin, Figshare, <title>,
    2024, DOI". zenodo_p3a has "A. Batayhi, <title>, version 1.1.7, Zenodo, 2026, DOI". Use "A. Batayhi, Zenodo, <title>,
    version 1.1.7, 2026, DOI: 10.5281/zenodo.24448979".
  - The guidelines let SI references be listed at the end of the main list, with a DAS note. liu2022emm8 and gao2026
    appear only in the ESI list. Either keep the separate ESI list (allowed) or move them and add "References cited in
    the ESI are included in the reference list of this article."
- T6. Cover letter: "If the manuscript is accepted, we intend to publish it open access under the TÜBİTAK ULAKBİM
  EKUAL agreement". Digital Discovery is gold OA only (rsc.org journal page, live: "Publishing model: Gold open
  access"), so open access is not a choice. Replacement: "If the manuscript is accepted, the article processing charge
  is to be covered by the TÜBİTAK ULAKBİM EKUAL agreement with the Royal Society of Chemistry; I am a member of the
  teaching staff of Yildiz Technical University and submit from my institutional address."
- T7. main_v2 l.814: "For the MOFs in our data set our search found one verified calorimetric source". MOF-801 is in
  the seven-point variant, not the confirmatory set. Replacement: "For the MOFs in our data sets (including the
  seven-point variant) our search found ...".

---

## Checked and found correct (no action)

### ESI vs v1.1.7
- Every Table S1-S9 caption except S3 (S1 above) is unchanged.
- The H3 domain is now written as "from 15 K below the lowest to 15 K above the highest measured temperature". This
  matches src/p3a/study.py l.204 (`T_lo, T_hi = m.temps.min() - 15.0, m.temps.max() + 15.0`) and main_v2 l.794, and is
  clearer than "within 15 K of all measured temperatures".
- The new Table S3 sentence "A fit can count in both the <0 and the >150 column" is true: P has 14 any, 10 negative and
  6 high; F-hard has 23, 20 and 16.
- "expansion coefficient" was renamed "capacity temperature coefficient". The use is consistent, and main_v2 l.752
  explains the old name.
- Note S3's added method paragraph is moved verbatim from v1.1.7 Methods.
- Note S7's MOF-801 averaging ("arithmetic mean over states ... not a loading-weighted integral") matches
  scripts/sensitivity.py mof801(): a 2000-point grid uniform in s, states with model uptake 0.19-0.20 g/g, and
  qst.mean().
- Note S6:
  - The data-set-variant additions are correct: the exact 95% interval is unadjusted, and equivalence uses the 90%
    interval while non-inferiority uses the upper 95% bound (main_v2 Table 3 note).
  - The class paragraph matches tab_class.tex (F-none 0.43/0.93, C1 0.99/1.47).
  - The MOF-801 and step-position paragraphs keep "descriptive". The "another sample" caveat is kept in main_v2 l.500.
- Cross-references resolve:
  - Fig. 2a = fig:verdicts (the second figure); "Methods, Admissibility" exists; "main text, Limitations" carries the
    MOF-801 supplementary-figure and occlusion items.
  - Notes S1-S7 are all defined, and the main text cites S1-S7.
  - main_v2.log and esi_v2.log have no undefined references.

### New references
There are 15 new keys, all in refs_main_v2.tex. refs_esi_v2.tex adds no key that is new to the program: kim2016 and
kim2018 were in refs_main.tex. Dropped: chen2022jcim, shimizu2021, sun2019 and trezza2022, together with their sentences.

| key | metadata (live) | citing sentence supported? |
|---|---|---|
| aif2026 | Ravichandran, Evans, Siderius, Kaskel, Vanduyfhuys, Van Speybroeck, Digital Discovery 2026, 5(11), 5157-5175, doi 10.1039/d6dd00699j: match | yes (extended AIF; vision LMs recover literature isotherms) |
| damour2022 | JMLR 23, paper 226, pp. 1-61, 2022; 40 authors in order: match (pages, T5) | yes (underspecification) |
| daw2020 | Daw, Thomas, Carey, Read, Appling, Karpatne, SDM 2020, 532-540, doi 10.1137/1.9781611976236.60: match | yes ("physical constraints are hard coded in the neural network architecture") |
| demsar2006 | Demšar, JMLR 7, 1-30, 2006: match | yes (Wilcoxon signed-rank over data sets) |
| haghpanah2023 | Haghpanah, Shade, Ind. Eng. Chem. Res. 2023, 62(51), 22141-22148: match | yes (SR "with no prior physical knowledge" fits stepped isotherms incl. water, "at one or more temperatures") |
| hodges1963 | Hodges, Lehmann, Ann. Math. Stat. 1963, 34(2), 598-611: match | yes |
| holm1979 | Holm, Scand. J. Stat. 1979, 6, 65-70 (OpenAlex): match | yes |
| isothermnet2025 | Lin, Zhong, Chen, Deng, npj Comput. Mater. 2025, 11, 225: match (title "Unified physio-thermodynamic descriptors via learned CO2 adsorption properties in MOFs") | yes (IsothermNet estimates uptake and ΔH_ads as outputs) |
| khan2025 | Khan, Mitra, Int. Commun. Heat Mass Transfer 2025, 168, 109443: match | UNVERIFIED (S5) |
| kim2026apen | Kim, Lee, Kang, Byun, Appl. Energy 2026, 421, 128220: match | yes (PR-Net with Henry/Fick/Faraday backbone beats soft-constraint PINN at 200 bar) |
| lakens2017 | Lakens, Soc. Psychol. Personal. Sci. 2017, 8(4), 355-362: match | partly ("requires", S6) |
| nosek2018 | Nosek, Ebersole, DeHaven, Mellor, PNAS 2018, 115(11), 2600-2606: match | yes |
| pan1998 | Pan, Ritter, Balbuena, Langmuir 1998, 14(21), 6323-6327: match | yes by title ("Examination of the Approximations Used in Determining the Isosteric Heat ... from the Clausius-Clapeyron Equation"); abstract not readable |
| park2017 | Park, Howe, Sholl, Chem. Mater. 2017, 29(24), 10487-10495: match | yes ("only 15 of the thousands of known MOFs" for CO2) |
| sanchezmedina2023 | Sanchez Medina, Linke, Stoll, Sundmacher, Digital Discovery 2023, 2(3), 781-798: match | yes (Gibbs-Helmholtz built into a GNN) |

### Statements
- Conflicts statement: "There are no conflicts to declare." This is exactly the live RSC wording.
- The Acknowledgements declare funding and AI use, where the guideline asks for them.
- The Author contributions use CRediT, as recommended.
- DAS facts:
  - Tag v1.1.7 resolves to c5ce7e2 on origin.
  - The files exist at c5ce7e2: data/open (README.md, isotherms_open.csv, SOURCES.csv, SHA256SUMS), LICENSE (MIT),
    requirements-lock.txt, results/dev_best_configs.json, results/model_configs_params.json, paper/tex/build_ms.py,
    paper/tex/make_tables.py, FREEZE_MANIFEST.json, CORRECTIONS_P3A.md, data/digitised_provenance/*.json (axis
    calibration, point counts) and data/digitisation_gate_log.csv (quality gates).
  - The counts 6+1 CC BY, 6+3 free and COF-432 subscription match data/open/README.md (13 confirmatory, 4 development).
  - Zenodo 24448979: v1.1.7, 2026-11-22, open, MIT, file ai-isotherm-thermo-c5ce7e2.zip, isDerivedFrom the GitHub repo;
    its conceptdoi is 10.5281/zenodo.24120764.
  - doi.org/10.5281/zenodo.24120764 redirects to zenodo.org/doi/... and the API resolves it to 24448979, the latest
    version. So 24120764 is the concept record of this repository.
- The live rules met: referee access to code and data during review (public repo plus a confidential upload),
  persistent repository with DOI (Zenodo), and most-recent plus archived DOIs. The representative-dataset rule needs M4.

### Cover letter
- Editor-in-Chief: "Alán Aspuru-Guzik" (rsc.org Digital Discovery page, live 2026-11-29; pubs.rsc.org was behind a bot
  check and was not bypassed).
- Rittig et al. 2023 (Digital Discovery 2, 1752) and Sanchez Medina et al. 2023 (2, 781) are correct per Crossref.
- Related manuscripts, checked against the hub STATUS and the repositories:
  - (1) Paper 1: title and authors match ai-mof-cof-dynamics/paper/manuscript.tex; under review at Digital Discovery;
    the ChemRxiv v1 (Batayhi only, different title) is correctly called "an earlier version"; it is cited twice in
    main_v2 (l.95, l.518).
  - (2) NATCHEMENG-26112686, submitted 2026-11-25.
  - (3) The title matches ai-harvester-cycles/CITATION.cff; submitted to AIChE J. 2026-11-23.
- "not under consideration elsewhere": true. JCIM desk-rejected on 2026-11-25 (STATUS), and the ACS Omega transfer was
  declined.
- "six practices" matches main_v2 l.597.
- The bullet claims match the text (9 of 26; 4; 1.10 with 0.93-1.65; 10 of 26 negative; seeds from 3.5% to 770% of q_ref).
