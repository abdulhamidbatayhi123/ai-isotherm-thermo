# Admissible but not necessarily accurate: hard constraints versus penalties for machine-learned water isotherms extrapolated in temperature

Code, results and pre-registration for the manuscript "Admissible but not necessarily accurate: hard constraints versus penalties for machine-learned water isotherms extrapolated in temperature" (A. Batayhi and H. Cankurt, submitted to Digital Discovery). An earlier version of the text was titled "Hard Constraints or Penalties? Temperature Extrapolation of MOF and COF Water Isotherms" (v1.1.7); the results are unchanged. Archived at doi:10.5281/zenodo.24653066 (this version) and doi:10.5281/zenodo.24448979 (v1.1.7, same results); all versions: doi:10.5281/zenodo.24120764. Paper 3A of a research program on machine learning and physics
for water sorption in metal-organic frameworks (MOFs) and covalent organic frameworks (COFs); Paper 1 is at
github.com/abdulhamidbatayhi123/ai-mof-cof-dynamics, Paper 2 at github.com/abdulhamidbatayhi123/ai-kinetics-discoverability.

**Question.** Does building monotonicity in pressure and a Henry limit into an isotherm model (a positive mixture
of Langmuir and cooperative terms with van't Hoff affinities, written as the derivative of one convex potential)
make its temperature extrapolation of measured water isotherms better than a relaxed version of the same model with
the conditions as training penalties, an unconstrained network, characteristic curves and dual-site Sips? Decided by
a test pre-registered and frozen before any confirmatory fit, on 13 materials (5 MOFs, 8 COFs).

**Results in one paragraph.** The hard-constrained model never produced a decreasing or negative isotherm (by
construction), while the penalty model at the weight chosen for accuracy did so in 9 of 26 extrapolations. The
accuracy comparison was inconclusive: error ratio 1.10 against the penalty model, 95% interval 0.93 to 1.65, so the
pre-registered non-inferiority margin of 1.25 was not met; the characteristic curves had the lowest median errors
among the models fitted to every material. In post hoc refits (ledgers X-7, X-8), a far heavier penalty weight removed every
violation above the counting tolerance without a clear change in the error ratio, but a weight chosen on the
development materials left violations in 4 of 26; a classical isostere extrapolation could not be told apart from
the hard model, but its isosteres crossed in 15 of 26. The hard model's heats were free in
sign; in 14 of 26 extrapolations its heat left 0 to 150 kJ/mol, and its worst extrapolation came from that freedom.
Numbers: `results/verdicts.json`, `results/vpen_weight_summary.json` and the files named in `paper/tex/bindings.json`.

| Path | What it is |
|---|---|
| `PREREG_P3A.md`, `FREEZE_MANIFEST.json` | the frozen pre-registration (tag `prereg-p3a-freeze`, commit 53cbc39) and the SHA-256 of every frozen file |
| `CORRECTIONS_P3A.md` | the public ledger: defects found before the freeze (P3A-1..25) and every analysis added after the verdicts (X-1..X-10) |
| `src/p3a/` | models, fitting, thermodynamic evaluators, scoring |
| `scripts/run_confirmatory.py`, `scripts/run_synthetic_h2.py` | the frozen confirmatory runs (they refuse to run if a frozen file changed) |
| `scripts/analyse.py`, `scripts/independent/cs_scorer.py` | the frozen analysis and the separately written second scorer |
| `scripts/descriptive_*.py`, `refit_diagnostics.py`, `step_position.py`, `explore_p_signs.py`, `explore_vpen_weight.py`, `analyse_vpen_weight.py`, `domain_split.py`, `truth_heat_range.py`, `isostere_baseline.py`, `heat_window_real.py`, `cell_summary.py`, `diag_summary.py`, `sens_verdicts_sharded.py` | post-verdict descriptive and exploratory analyses (ledger X-1..X-8) |
| `scripts/launch/` | the command files that started the long runs (see its README) |
| `results/`, `logs/` | every run record and every result file |
| `paper/` | figure scripts (`fig_*.py`, provenance in `paper/figures/*.prov.json`), the manuscript and SI sources and their build (`paper/tex/build_ms.py`), submission files |
| `data/` | dataset summary, inclusion log, digitisation provenance and gates |
| `data/open/` | the isotherm point lists whose sources are CC BY 4.0 (7 materials), and how to obtain every other list (`data/open/README.md`) |

**Reproduce.**
- Environment: Python 3.12 with the versions in `requirements-lock.txt`; tests: `python -m pytest -q`.
- Data: the runs read the data set `data/raw/dataset/isotherms.csv` (17 materials; its SHA-256 is in the freeze
  manifest). The data are third party, so each point list follows its source's licence (`data/open/README.md`):
  the 7 materials with CC BY 4.0 sources are in `data/open/isotherms_open.csv` (lines copied verbatim from the data
  set); for 9 more, `scripts/digitise_sources.py` and `scripts/build_dataset.py` extract the points from free sources
  (NIST/ARPA-E database records, open-access source data and supporting information); one (COF-432) comes from a
  subscription article. A regenerated data set can be checked against the hash in the freeze manifest.
- Results: every result file is rebuilt from the run records by the analysis scripts above; the figures by
  `paper/fig_*.py`; the tables by `paper/tex/make_tables.py`.
- Manuscript: `python paper/tex/build_ms.py --final` (needs the `tectonic` LaTeX engine on PATH, or `TECTONIC` set to
  it) compiles the article and the SI and checks every number in the text against its source file.

## Reviewer path (Digital Discovery)

All commands from the repository root, Python 3.12 with `requirements-lock.txt`, `PYTHONPATH=src;scripts` (Windows) or
`src:scripts` (Linux/macOS).

1. Recompute the verdicts from the run records with the frozen analysis code (about 5 min):
   `python scripts/analyse.py` (reads the sharded run records; `results/verdicts.json` must not change: `git diff results/verdicts.json`).
2. Regenerate every table from the run records (no refitting): `python paper/tex/make_tables.py --check` (exit 0 means
   every `tab_*.tex` equals the committed file; the Digital Discovery sources in `paper_dd/` use the same tables).
3. Check every number in the Digital Discovery text against its source file: `python paper_dd/tools/gate_v2.py .`
   (0 failures expected; it also confirms that the results, data and analysis code (src/, scripts/) are identical to
   v1.1.7, commit c5ce7e2; run it in a git clone of the repository, not in the Zenodo zip, because it compares against
   that commit).
4. Build the Digital Discovery PDFs: in `paper_dd/`, `tectonic -X compile main_v2.tex` and `esi_v2.tex`; the
   figures are drawn by `paper_dd/figure_scripts/*.py` from the result files.
5. Full confirmatory rerun: in a fresh clone, with the full data set in place (step 6; the scripts refuse to run
   unless `data/raw/dataset/isotherms.csv` matches the freeze manifest), move `results/confirmatory_runs.shard*.jsonl`
   and `results/synthetic_h2.shard*.jsonl` aside, then run `python scripts/run_confirmatory.py --shard k/4` for
   k = 0..3 (see `scripts/launch/`) and `python scripts/run_synthetic_h2.py`; the confirmatory fits took about 26 h of
   recorded fit time on one CPU core (432 run records).
6. Point lists that cannot be redistributed: rebuilt by the scripts named in `data/open/README.md`; the SHA-256 of
   the full data set is in `FREEZE_MANIFEST.json`. For peer review they are in the confidential file uploaded with the
   submission.

Licence: MIT for code. Third-party data keep their own licences (see `data/INVENTORY.md`).
