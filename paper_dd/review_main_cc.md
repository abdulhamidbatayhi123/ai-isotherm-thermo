# Adversarial fact-check of paper_dd/main_v2.tex against v1.1.7 (c5ce7e2)

Scope: words and claims of `paper_dd/main_v2.tex` (966 lines) compared with `paper/tex/main.tex` and `si.tex`
(v1.1.7), `PREREG_P3A.md`, `CORRECTIONS_P3A.md`, `results/*.json(l)` and `paper_dd/esi_v2.tex`. Bound values
(\V, \W) were not re-checked. The 19 new bindings in `tools/bindings_v2_delta.py` were checked: each one measures what
its sentence says. The 15 citation keys that are new in v2 were checked against their Crossref/OpenAlex records (title
and abstract; no e-mail sent).

Classes: **MUST** = wrong, unsupported or overclaimed; **SHOULD** = misleading or unclear; **STYLE** = wording or consistency.

Things checked and found correct (no finding):
- The Holm explanation (L277-280). Unadjusted p = 0.191, 0.216, 0.376, 0.414 (results/verdicts.json). Adjusted:
  4x0.191 = 0.764, 3x0.216 = 0.649, 2x0.376 = 0.751 and 0.414 are all lifted to 0.764. The sentence is right.
- "24 of its 26 extrapolation fits" (L529). `diag_summary.json` cells.P has fits = 26 and fits_with_negative_alpha = 24.
- h3q_p_both (2) = 10 + 6 - 14. Correct.
- The new % bindings (sulfo_*_pct, ps_*_pct, vp_so3h_pct, p_482_pct, e_min_lo_pct, e_floor_pct) are 100x the v1.1.7
  values. h2_da_vp_lo/hi are the 95 % bounds of H2-DA-V-pen. fit_h and fit_med_s are the per-record `seconds`
  (all 5 seeds) of the 432 confirmatory records.
- Fig. 1 does contain "not constrained: the sign of the heat". The Fig. 3 legends give E in %. Fig. 2b shows every
  model listed.
- "a few thousand parameters" (Limitation 7). The largest model in Table S8 has 2241.
- New citations that support their sentences: daw2020 (constraints hard-coded in the architecture),
  sanchezmedina2023 (Gibbs-Helmholtz GNN), isothermnet2025 (IsothermNet outputs uptake and heat of adsorption),
  kim2026apen (hard-constraint PR-Net beats a soft-constraint PINN when extrapolating in pressure), haghpanah2023 (SR
  fits stepped water isotherms "measured at one or more temperatures"), park2017 (only 15 MOFs have enough repeated
  CO2 measurements), pan1998 (approximations in Clausius-Clapeyron), nosek2018, hodges1963, holm1979, demsar2006,
  aif2026 (AIF extended for AI digitization of literature isotherms). nooraiepour2026: the abstract confirms
  "Van't Hoff temperature dependence is incorporated through thermodynamic feature engineering" and penalty terms
  for monotonicity.
- Limitations and pre-registered results present in v1.1.7 but moved out of the main text all appear in esi_v2.tex.
  Moved items: class split, I-mid ratios, F-rel/P-K/Spearman, sv_none variant, MOF-801 data caveats, X-9 strip
  counts, X-10 details, the held-out heat window, and step errors per model. No v1.1.7 limitation was dropped.

---

## MUST

**M1. L358-360: "Models with a free temperature structure fared no better: F-hard, ... and V-pen and V-none 12 and 15"**
V-pen and V-none are in the van't Hoff column, not the free-temperature column (Table 1: "van't Hoff per term"). v1.1.7
L343-345 kept them apart: "The free temperature network F-hard ... had 23 such fits. The penalty model and the same
function without a penalty had similar counts". This is a terminology misattribution.
Replace with: "Other models fared no better: F-hard, which shares P's shape constraints, had \V{h3q_fhard_any}{23} fits
with heats out of range, and V-pen and V-none, whose heats are as free in sign as P's, \V{h3q_vp_any}{12} and
\V{h3q_vn_any}{15}, with undefined heats besides where their isotherms decreased;"

**M2. L573-575: "...approximate invariance was enough, and these results give no reason to prefer a van't Hoff
mixture over this common temperature model for water in MOFs\cite{liu2020}"**
This generalizes from "these frameworks" (v1.1.7 L612-613: "for water in these frameworks") to "MOFs". The subgroup
estimates in the ESI contradict it: on the MOFs, R against A-hard is 0.69, so P was the more accurate model there
(ESI Note S6, cls_h1c_mof). A-hard's advantage came from the COFs (2.67). "Approximate invariance was enough" is a new,
untested interpretation: H1c is inconclusive, and the "lowest median error" is descriptive.
Replace with: "...yet over these short steps the characteristic curves had the lowest median errors (descriptive), and
these results give no reason to prefer a van't Hoff mixture over this common temperature model\cite{liu2020} for
water in these frameworks."

**M3. L328-330: "Exact refits ... showed that the violations are not an artefact of the penalties acting only within
15 K of the training temperatures"**
X-9 only locates the violations. CORRECTIONS_P3A.md X-9 says: "whether V-pen fitted with the pre-registered collocation
range would violate less was not tested." Also, "the violations" is general, but F-pen, A-pen and F-none each had one
fit that violated only beyond the penalized range (ESI Note S6).
Replace with: "Exact refits of the reported seeds (post hoc, \V{x9_n}{156} refits) located the violations: every
violating fit of V-pen (\V{x9_vp_col}{9}) and V-none (\V{x9_vn_col}{8}) violated inside the penalized range, within
\V{col_dt}{15}~K of the training temperatures (Note~S\snote{6}); whether V-pen fitted with collocation points over
the whole H3 domain would violate less was not tested."

**M4. L518-519: "A penalty also acts only at its collocation points, so even the heaviest weight left sub-tolerance
decreases."**
The causal "so" covers all 5 remaining fits, but only 2 of them had the penalty exactly zero on its collocation points
(`vpen_weight_summary.json`, row 3: violating_strict 5, strict_fits_with_mono_term_zero 2, fits_mono_term_nonzero 3).
v1.1.7 L543-545 gave the numbers without the causal claim.
Replace with: "A penalty also acts only at its collocation points: at the heaviest weight, \V{vw_strict3}{5} fits still
had sub-tolerance decreases, \V{vw_zero3}{2} of them where the penalty was exactly zero."

**M5. L516-518 (new citation claim): "in surrogates of MOF water-adsorption beds, a physics-residual penalty likewise
helped transfer at a small weight and hurt at larger ones\cite{batayhi2026}"**
Paper 1 (`ai-mof-cof-dynamics/paper/manuscript.tex` L441) says the residual "helps only at small weights". Its ESI
(`si_moved.tex` L373) says that "every larger weight ... is worse", which means worse than the best weight, not worse
than the data-only twin. Paper 1's ledger (`si_ledger.tex` L237) warns that a "hurts" reading was a weighting artifact.
"Likewise" also matches two different phenomena: here, a weight chosen on tuning materials did not transfer
admissibility; there, the accuracy depended on the size of the weight.
Replace with: "...in surrogates of MOF water-adsorption beds, a physics-residual penalty improved transfer to unseen
materials only at small weights\cite{batayhi2026}." (or drop the sentence).

**M6. L685-687: "...and it suggests that when a model is fitted to few conditions, a guarantee by construction is worth
adopting for the guarantee alone."**
This is a new recommendation, generalized beyond water sorbents. It ignores the result that a cost of up to 65 % was
not excluded (L521, L604). The Introduction (L167) states the "adopt for the guarantee alone" logic only as
conditional on "no accuracy cost", and that condition was not shown. v1.1.7 has no such sentence.
Replace with: "...and, where a guarantee is wanted, building it into the model cost no detectable accuracy here,
although a cost of up to \V{h1b_cost_pct}{65}\% could not be excluded."

**M7. L765-766 (new claim): "the comparison of P with V-pen therefore compares two routes to the same admissible set"**
This is wrong as stated. V-pen's monotone, Henry-satisfying members include functions outside P's class, for example
a term with a negative capacity inside an increasing sum, or free exponents. The penalty is also soft, so it does not
define a set. The ESI (Note S4) describes V-pen as "capacities free in sign and every exponent free".
Replace with: "...therefore compares two routes to admissible isotherms, a constraint built into the class and a
relaxed class with a penalty, and cannot separate the penalty from the relaxation (Limitations)."

**M8. L957-959 (Acknowledgements): "The first author designed the study, directed all work, made or approved every
scientific decision, and reviewed, verified and edited all content"**
This conflicts with the user's standing AI-declaration wording (memory `ai-declaration-wording.md`): "Frame AI strictly
as a tool. Never imply it made decisions", and "write 'reviewed and edited all content', not 'verified ...'". v1.1.7
said "made every scientific decision, and reviewed and edited all content". "Made or approved" implies that the tool
made some decisions. "Directed all work" casts the author as a supervisor, which the user rejected.
Replace with: "The first author designed the study, made every scientific decision, and reviewed and edited all
content produced with these tools;"

---

## SHOULD

**S1. Abstract L73-75: "the results point to the temperature dependence and the number of measured temperatures as
what to constrain or measure next."**
This contradicts L577-578 ("The number of temperatures was not varied here, so its effect is an interpretation, not a
result"). v1.1.7's abstract named only the temperature dependence.
Replace with: "...the results point to the temperature dependence as what to constrain next and suggest, without
testing it, that more measured temperatures matter."

**S2. Abstract L72-73: "restarts of nearly equal training loss differed ..."**
The equal training losses come from post hoc refits (L470: "refits, post hoc"; X-4/X-6).
Add "(post hoc refits)" after "worst case".

**S3. Abstract L60 and Intro L89: "it matters most when a model must extrapolate" / "The choice matters most where a
model must extrapolate, because there no data correct it."**
This is a new, uncited claim that is not in v1.1.7.
Replace "matters most" with "matters especially" and drop ", because there no data correct it" (or cite a source).

**S4. Intro L98: "Few measured temperatures make both estimates fragile."**
The two cited sources speak to temperature spacing (nuhnen2020) and method choice (heinselman2026). The Mg-SU-102 example
from v1.1.7 L66-68 (oppenheim2025: only 25 to 40 °C judged reliable for heat fits), which supported the sentence, was
dropped.
Replace with: "Estimates from few temperatures are delicate." and restore the Mg-SU-102 sentence, or soften the
sentence to what the citations say.

**S5. Intro L105-106: "Invariance is usually shown by overlaying curves, without a quantitative error"**
v1.1.7 supported this with examples (MIL-160\cite{solovyeva2021}, Al-fumarate\cite{trezza2022}). v2 removed them, so the
claim now has no citation.
Restore "as for MIL-160 ...\cite{solovyeva2021} and Al-fumarate ...\cite{trezza2022}" (the c14/c35 bindings), or add
one citation.

**S6. Intro L108-109: "their heats diverge at low coverage in their usual forms"**
The qualifier was dropped. v1.1.7 L82: "in their usual forms, with temperature-dependent exponents".
Replace with: "...in their usual forms, with temperature-dependent exponents, their heats diverge at low coverage".

**S7. Intro L114: "Temperature is usually a plain input"**
This is stronger than v1.1.7 ("In several recent examples temperature is a plain input"). No survey supports
"usually".
Replace with: "In several recent examples temperature is a plain input:".

**S8. Intro L156-159: "...symbolic regression fits stepped water isotherms ...\cite{haghpanah2023}; with zero uptake at
zero pressure, a finite Henry slope and monotonicity imposed as hard constraints it stalled ...\cite{fox2024}"**
"It" makes the two studies read as one. Fox et al. used other systems (PySR and Bayesian Machine Scientist) on
"experimental, historical datasets", not stepped water isotherms (Crossref abstract).
Replace with: "...\cite{haghpanah2023}; in another study, on historical adsorption data sets, symbolic regression
stalled when zero uptake at zero pressure, a finite Henry slope and monotonicity were imposed as hard constraints, and
could improve when they were soft, depending on the data set\cite{fox2024}."

**S9. Contribution 4, L199: "Descriptive and exploratory evidence that the temperature dependence is the next thing to
constrain"**
This is stronger than v1.1.7 ("evidence that points to the temperature dependence as the next thing to constrain").
Replace with "...evidence that points to the temperature dependence as the next thing to constrain: P's heat, whose
sign is not constrained, was negative in ... (post hoc split of a pre-registered count), ..."

**S10. L353-358: "A heat above 150 kJ/mol near saturation is not by itself a defect of the model ..."**
Read in context, this explains P's 6 high-heat fits as saturation effects. But 2 of the 6 began at 0.055 and 0.085 q_ref
(v1.1.7 L341-343; ESI Note S6; X-9). The main text no longer says so.
Add: "(in \W{x9_p_hi_sat}{four} of P's \W{x9_p_hi_n}{six} such fits only above \V{x9_p_hi_satq}{0.81}~$\qref$; Note~S\snote{6})".

**S11. L401: "Against the penalty model the differences were small"**
The next words report R = 0.66 (HS), a 34 % difference that is larger than the 25 % margin. The phrase is inherited from
v1.1.7 but is internally inconsistent.
Replace with "Against the penalty model the differences were mixed".

**S12. L404-405: "equivalent to it on the Dubinin--Astakhov family ($R = 0.98$, 0.77 to 1.21)"**
The 95 % interval newly added in v2 reaches below 0.8. Equivalence is judged on the 90 % interval (Table 4 footnote),
which is 0.80 to 1.12 (verdicts.json H2-DA-V-pen R_ci90). As printed, the reader sees an apparent contradiction.
Either give the 90 % interval ("90\% interval 0.80 to 1.12", which needs two new bindings) or remove the new
interval as in v1.1.7.

**S13. L419-420 (Fig. 4 caption): "Families inside or next to a model's class favour that model by design"**
This is stronger than the main text (L393-394: "reflect the benchmark design as much as the models") and than v1.1.7
(which only located the families).
Replace with: "Families inside or next to a model's class may favour that model:".

**S14. L427-428: "the first sentence of each part says which."**
This is false for "Absolute errors", "Constraints at equal structure" and "Seed spread": their first sentences carry no
label.
Replace with: "Everything in this section is descriptive or was specified after the verdicts, as labelled."

**S15. L455-456: I-mid "(descriptive; Note S6)"**
The qualifier was dropped. v1.1.7 L451: "descriptive and unadjusted, with code written after the verdicts" (X-2).
Replace with "(descriptive and unadjusted, code written after the verdicts; Note~S\snote{6})".

**S16. L477: "an instance of underspecification, in which fits of equal quality on the training data differ where
they are used\cite{damour2022}"**
D'Amour et al. define underspecification as predictors with equivalent held-out performance in the training domain,
not equal training loss.
Replace with: "...in which predictors that are equally good in the training domain differ where they are
used\cite{damour2022}".

**S17. L512-513: "The post hoc refits show why a penalty is hard to arrange"**
This is a causal generalization from one model and one weight grid. v1.1.7: "show what a penalty needs to do better".
Replace with: "The post hoc refits show what a penalty needed here:".

**S18. L537-539: "A recent sorption model makes the opposite choice, ... \cite{nooraiepour2026}; here, the free sign gave
the worst extrapolation."**
The citation itself is supported (abstract: penalty terms for monotonicity; van't Hoff through feature engineering).
But the juxtaposition implies that the cited approach is worse, which was not tested. "The free sign gave the worst
extrapolation" is a post hoc causal reading that is not labelled as such.
Replace with: "...\cite{nooraiepour2026}. Here, P's worst extrapolation came from a term with the wrong sign (post hoc)."

**S19. L544-545: "over all materials its error relative to P was 0.81 (0.54 to 1.05)"**
v2 dropped v1.1.7's clarification "(P-sign's error over P's, the inverse of the ratio in Table 2)". Table 2 prints
R = 1.23 (0.95-1.86) for P-sign, so readers see two different numbers for one comparison.
Restore: "its error relative to P (P-sign's error over P's, the inverse of the ratio in Table~\ref{tab:cells}) was ...".

**S20. L570-571: "although its isotherm decreased unless read from its monotone envelope"**
This reads as "always". It happened in 15 of 26 extrapolations (v1.1.7 L607-608; L524).
Replace with: "although in \V{iso_fold}{15} of \V{h3_fits}{26} extrapolations its isotherm decreased unless read from its
monotone envelope".

**S21. L618-619 (Limitation 1): "The 13 confirmatory materials are all the MOFs and COFs with water isotherms at three
or more temperatures that passed our inclusion rules"**
"All" contradicts Limitation 2, which says one data set (MOF-801) was missed. v1.1.7: "the number of MOFs and COFs ...".
Replace with: "...are all those our search found with water isotherms at three or more temperatures that passed our
inclusion rules".

**S22. L625-626: "The pre-registered check found the excluded materials less, not more, invariant"**
This is stronger than the ESI's own wording (esi_v2 L147-148: "the excluded materials are not shown to be more
invariant") and than v1.1.7 ("did not refute it"). The evidence is a comparison of two medians with no test.
Replace with: "The pre-registered check did not show the excluded materials to be more invariant (median spread of
$A(q)$ ... against ...)".

**S23. L674-675 (Conclusion 3): "A penalty weight that removed the violations had to be found on the confirmatory
materials"**
"Had to" asserts necessity. Only one development rule and one 3-weight grid were tried. v1.1.7: "removed the
violations only when it was found on the test materials".
Replace with: "In post hoc refits, the only penalty weight that removed the violations was found on the confirmatory
materials;".

**S24. L814-817: "For the MOFs in our data set our search found one verified calorimetric source, ... MOF-801"**
MOF-801 is not in the confirmatory data set. It enters only the 7-point variant and the descriptive check. As written,
the sentence contradicts L183 ("None of the 13 materials has a calorimetric water heat"). v1.1.7: "For MOFs with
multi-temperature isotherms".
Replace with "For MOFs with multi-temperature water isotherms our search found ...".

**S25. L817-819 (new citation): "simultaneous calorimetric and uptake measurements of water on MIL-101(Cr) found one of
the tested isotherm equations consistent with both\cite{khan2025}"**
Neither Crossref nor OpenAlex has an abstract. The title ("Identifying consistent adsorption isotherm equation for
water vapour/MIL-101(Cr) pair using calorimetric measurements") supports "consistent" but not "simultaneous".
Verify on the article, or write "calorimetric measurements of water on MIL-101(Cr) were used to identify an isotherm
equation consistent with them\cite{khan2025}".

**S26. L873-875: "fixed in advance, as equivalence testing requires\cite{lakens2017} and method-comparison protocols
recommend\cite{ash2025}"**
The attributions have shifted. Lakens's abstract gives "recommendations to prespecify equivalence bounds" (recommends,
not requires). Nothing in Ash et al.'s abstract says a margin must be fixed in advance. v1.1.7 cited ash2025 only as
"in line with protocols for practically significant method comparisons".
Replace with: "...fixed in advance, as recommended for equivalence tests\cite{lakens2017} and in line with protocols for
practically significant method comparisons\cite{ash2025}."

**S27. L957 (Acknowledgements): "the analyses added at these internal reviews are X-7 to X-10"**
CORRECTIONS_P3A.md: X-4 was added "in answer to the fresh-eyes review R1", X-5 at "review R1 B1", and X-6 "after the
review R1 diagnostics". The range is incomplete.
Replace with "X-4 to X-10" (or "X-4, X-5 and X-7 to X-10"), after the author confirms which reviews were AI-run.

**S28. L862-863: "The session records can be provided to the editor on request."**
This is a new commitment that v1.1.7 did not make. The author must confirm that it is wanted and possible.

**S29. L929-931, L861, L959: the "manuscript build ... checks every number in the text against its source file"**
The archived build (`paper/tex/build_ms.py`, tag v1.1.7) checks the v1.1.7 text. The v2 text is checked by
`paper_dd/tools/gate_v2.py`, which is not in the cited archive (c5ce7e2 / Zenodo 24448979).
Either deposit paper_dd with a new archive version and cite it, or write "...checks every number of the archived
manuscript against its source file; the numbers of this article are checked by the same bindings
(paper_dd/tools/gate_v2.py)".

**S30. L946: "provided to the editor, referees and data reviewer as a confidential file uploaded with the submission"**
This is a new commitment. The file must exist at submission time (action item, not a text fault).

---

## STYLE

- **T1. L221-222, L190, L697: "a second scorer, written separately from the frozen text"** can read as "independently
  of the frozen text". v1.1.7 L186 had "written separately from the frozen text alone". Use "written from the frozen
  text alone, without importing the analysis code".
- **T2. L304-305 (Fig. 2 caption): "dashed line, the margin ..." and "below the dashed rule, ... F-hard"** name two
  dashed elements. Use "vertical dashed line, the margin ...; below the horizontal dashed rule, ...".
- **T3. L305-306 (Fig. 2 caption): "for every cell of the factorial grouped by shape constraint"**. Panel b also shows
  C1 and F-rel, which are not cells, and plots C1 under "hard", whereas Table 1 calls C1 "monotone by construction".
  Use "for P, the other cells, C1 and F-rel, grouped by shape constraint (C1 with the hard models)".
- **T4. L540: "(P-sign; post hoc, Methods)"**. The v2 Methods no longer define P-sign; the definition is in Note S4. Use
  "(P-sign; post hoc, Note~S\snote{4})".
- **T5. L544: "where on the grid not analyzed"** is ungrammatical. Use "where on the grid was not analysed".
- **T6. Mixed spelling.** "favour" (L419), "artefact" (L329) and "labelled" (L841) are British; "favored" (L289),
  "favorable" (L625), "analyzed" (L544), "modeling" and "digitization" are American. Pick one; RSC accepts either.
- **T7. L752-753: "(called an expansion coefficient by analogy with Dubinin's thermal-expansion term)"**. This is a
  new, uncited historical claim. Cite a Dubinin source or drop it.
- **T8. L227 (Table 1 caption): "P is the hard van't Hoff cell (V-hard)"**. "V-hard" appears only here and in Fig. 1b.
  This is acceptable if it is meant as an alias. Otherwise drop it.
- **T9. L709: schweng2023pre (a preprint) listed among "published studies"**. v1.1.7 explained it separately. Add
  "(COF-SO$_3$H from the preprint's supporting information, Table~S1)".
- **T10. L388: "P returned a heat in every task (zero failed tasks)"**. A task can fail with a heat returned (too few
  states, unreachable loading). v1.1.7's "P's heat test never failed" is exact.
- **T11. L593: "no calorimetric heat exists for the confirmatory materials"**. Methods L814 say only that "our search
  found" none. Use "none was found".
- **T12. L766-767 and Limitation 6: "Any penalty comparator must relax the function class, because a monotonicity
  penalty is identically zero on the constrained class"**. This new argument is valid for the monotonicity term (P's
  class is monotone) but is not in v1.1.7 or PREREG. Keep it, but phrase it as the authors' reasoning ("we relaxed
  the class because ...").
