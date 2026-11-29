"""Phase 2 rewrite of the Digital Discovery sources of Paper 3A: main_dd.tex / esi_dd.tex (Phase 1, format-only
conversion of v1.1.7) -> main_v2.tex / esi_v2.tex. Every change is an explicit, labelled edit (MS_AUDIT_DD item or
decision D1-D9); an edit whose old text is not found exactly once stops the script. No number is typed: every number
in new text is a \V/\W binding of the v1.1.7 bindings.json or of tools/bindings_v2_delta.py.

    python tools/edits_v2.py <phase-1 sources dir>      # writes main_v2.tex, esi_v2.tex and tools/edits_v2_log.txt
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
MAIN, ESI = [], []      # (ids, kind, a, b, new): kind 'sub' replaces a; kind 'block' replaces a..b (b kept)

def sub(ids, old, new, doc=MAIN):
    doc.append((ids, "sub", old, None, new))

def suball(ids, old, new, count, doc=MAIN):
    doc.append((ids, "suball", old, count, new))

def block(ids, start, end, new, doc=MAIN):
    doc.append((ids, "block", start, end, new))

TITLE = ("Admissible but not necessarily accurate: hard constraints versus penalties for machine-learned water "
         "isotherms extrapolated in temperature")
OLD_TITLE = "Hard constraints or penalties? Temperature extrapolation of MOF and COF water isotherms"

# ------------------------------------------------------------------ front matter
block("header comment", "% Digital Discovery (RSC) resubmission draft", "\\documentclass",
"""% Digital Discovery (RSC) resubmission of Paper 3A (ai-isotherm-thermo), version 2 (presentation rewrite of the frozen
% v1.1.7 study, commit c5ce7e2; built by tools/edits_v2.py from the Phase-1 conversion main_dd.tex). No number changed:
% every number is bound to a result file at c5ce7e2 (tools/gate_v2.py). RSC-like single-column layout.
""")
sub("D1 M1 T22 (PDF metadata)", "pdftitle={" + OLD_TITLE + "}", "pdftitle={" + TITLE + "}")
sub("D1 M1 T22 (title)", "\\setstretch{1.15} " + OLD_TITLE + "\\textsuperscript", "\\setstretch{1.15} " + TITLE + "\\textsuperscript")
sub("S34 S39 (ESI note lists the new Notes S5-S6)",
"""and the penalty-weight refit (Tables S1--S9); confirmatory isotherms (Fig.~S1); synthetic worlds
and power, synthetic truths for the heat, digitization error and model definitions (Notes S1--S4).""",
"""and the penalty-weight refit (Tables S1--S9); confirmatory isotherms (Fig.~S1); synthetic worlds
and power, synthetic truths for the heat, digitization, model definitions, the analyses added after the verdicts and
further post hoc results (Notes S1--S6).""")

block("D2 M2 (abstract = ABSTRACT_REWRITE version A, with a 'Here we' sentence)", "\\begin{abstract}", "\\end{abstract}",
"""\\begin{abstract}
Physical laws can be built into machine-learning models, holding for every parameter value, or added to the
training loss as penalties. Which to use remains open, and it matters most when a model must extrapolate. Here we
compare the two in a pre-registered benchmark with a fixed equivalence margin and frozen analysis code. Learned and
classical models of water isotherms of \\V{n_conf}{13} metal-organic and covalent organic frameworks predicted the
isotherm at the highest or lowest measured temperature, \\V{step_lo}{5}--\\V{step_hi}{25}~K outside the training range.
A potential-based model, monotone by construction, never predicted falling or negative uptake. Its penalty-trained
counterpart did in \\V{h3_vpen}{9} of \\V{h3_fits}{26} extrapolations at its accuracy-tuned weight, and in
\\V{vw_sel_in}{4} at a weight chosen post hoc on separate development materials. Accuracy could not be separated
from that of the penalty model (error ratio \\V{h1b_R}{1.10}, \\V{ci_main}{95}\\% confidence interval
\\V{h1b_lo}{0.93}--\\V{h1b_hi}{1.65}) or of three other comparators; a cost above the \\V{sesoi_pct}{25}\\% margin was not
excluded. Characteristic-curve models had the lowest median errors (descriptive). The temperature dependence was left
free, and the constrained model's isosteric heat was negative in \\V{h3q_p_neg}{10} of \\V{h3_fits}{26} extrapolations
(post hoc split of a pre-registered count of \\V{h3q_p_any}{14} outside \\V{qst_lo}{0}--\\V{qst_hi}{150}~kJ\\,mol$^{-1}$).
With two training temperatures, restarts of nearly equal training loss differed in held-out error by more than two
orders of magnitude in the worst case. Built-in constraints thus bought guarantees, not detectable accuracy; the
results point to the temperature dependence and the number of measured temperatures as what to constrain or measure
next.
""")

# ------------------------------------------------------------------ Introduction
block("M3a M3b M3c M3d S1 S2 S40 S48 T1-T8 A1 A2 A3 A9 B1 B4 (Introduction rewritten: general question first)",
"\\section{Introduction}", "\\section{Results}",
"""\\section{Introduction}

Physical laws can be imposed on a learned model in two ways: built into the function, so that they hold for every
parameter value, or added to the training loss as penalties, so that they hold approximately where the penalty is
evaluated. The evidence on which works better is mixed. Hard output constraints on deep networks proved feasible but
no better than soft ones\\cite{marquezneila2017}; in neural emulators of convection for climate modeling, constraints
built into the architecture enforced conservation laws to within machine precision without degrading
performance\\cite{beucler2021}; and networks trained with the residual of a differential equation as a
penalty\\cite{raissi2019} can face an ill-conditioned optimization and fail to learn the physics they are penalized
for\\cite{krishnapriyan2021}. The choice matters most where a model must extrapolate, because there no data correct it.
Water sorbents give a demanding test. Sorbents built from metal-organic frameworks (MOFs) and covalent organic
frameworks (COFs) are studied for atmospheric water harvesting\\cite{solovyeva2021,nguyen2020} and for adsorption heat
pumps and chillers\\cite{henninger2012,delange2015,lenzen2019}, which run between temperatures: a MOF-801 cooling cycle
adsorbs at \\V{c34_ads}{30}~\\textdegree C and regenerates at \\V{c34_reg_lo}{80} to \\V{c34_reg_hi}{85}~\\textdegree
C\\cite{solovyeva2018}. Designing such a cycle needs the uptake at temperatures where no isotherm was measured, and the
isosteric heat, which enters cycle and bed models\\cite{lenzen2019,batayhi2026}; both are usually estimated from
isotherms measured at only a few temperatures.

Few measured temperatures make both estimates fragile. A practical guide asks for isotherms spaced by \\V{c06_dT}{20}~K or less for a
Clausius--Clapeyron heat and advises against extrapolation beyond the measured range\\cite{nuhnen2020}, and in an
interlaboratory comparison on the same material, methodological choices in the Clausius--Clapeyron approach
contributed to large discrepancies between laboratories\\cite{heinselman2026}. For Mg-SU-102, the authors measured
isotherms from \\V{c33_lo}{15} to \\V{c33_hi}{55}~\\textdegree C but judged only those from \\V{c33_heat_lo}{25} to
\\V{c33_heat_hi}{40}~\\textdegree C to have enough data points for reliable heat fits\\cite{oppenheim2025}. Two classical
temperature models are common. In the characteristic curve, the uptake is a function of the adsorption potential
$A = RT\\ln(p_{\\mathrm{sat}}/p)$, the isotherms of all temperatures are expected to fall on one curve, and that curve
is used to model cycles\\cite{liu2020}; within this approach, in its simplest form, the isosteric heat is the
vaporization enthalpy plus $A$\\cite{lenzen2019}. Invariance is usually shown by overlaying curves, without a
quantitative error, and it is not exact: the Mg-SU-102 curves shift slightly toward lower energies as the temperature
rises\\cite{oppenheim2025}, and MOF-303 loses a large part of its capacity between \\V{c59_lo}{25} and
\\V{c59_hi}{45}~\\textdegree C\\cite{hastings2024}. Statistical thermodynamics gives a characteristic curve when added
sorbate contributes purely energetically, and a temperature-dependent isotherm when sorbate number correlates with
entropy\\cite{shimizu2021}. The other route, Langmuir or Sips sites with temperature-dependent parameters fitted to
isotherms at several temperatures\\cite{lenzen2019,siperstein2021}, has its own defects: Sips and Freundlich terms do
not reduce to Henry's law at zero pressure (their slope there is zero or infinite), in their usual forms their heats
diverge at low coverage, and models that all fit the isotherms well disagree on the heat wherever they extrapolate
beyond the measured loadings\\cite{siperstein2021}. A physics-based alternative is classical density functional theory
with PC-SAFT; from a single isotherm, it extrapolated isotherms of N$_2$, CH$_4$ and CO$_2$ in MOFs to other
temperatures better than Langmuir or T\\'{o}th models did\\cite{mayer2024}.

Machine-learned isotherm models add flexibility but little thermodynamics. Temperature is usually a plain input: one
network predicted methane isotherms of \\V{l24_n}{17{,}644} MOFs from \\V{l24_lo}{278} to \\V{l24_hi}{338}~K and was
extrapolated to \\V{l24_x1}{268} and \\V{l24_x2}{358}~K\\cite{dong2025}; another predicted methane isotherms at other
temperatures from one at \\V{l_kim20_T}{298}~K\\cite{kim2020}; for water, adsorption properties were predicted from
structural and chemical features with the operating conditions as inputs\\cite{zhang2023}, and water isotherms from
pressure and structural properties\\cite{liu2023}. A graph transformer extrapolates MOF isotherms in pressure, not
temperature, from a few points\\cite{chen2022jcim}. Where heats appear, they are separate outputs\\cite{isothermnet2025}:
a neural ordinary differential equation learns $\\mathrm{d}q/\\mathrm{d}p$ at one temperature, observes monotonicity
without imposing it, and predicts the heat with a second network\\cite{lin2025}, and a zeolite study joined a learned
loading at \\V{l04_T}{300}~K and an independently learned heat through an integrated Clausius--Clapeyron step with a heat
that depends on loading but not on temperature\\cite{daou2024}. A physics-constrained network for propylene/propane
separation in MOFs matches the accuracy of conventional models with a small fraction of their training data and is
reported to extrapolate well\\cite{huan2026}. Where physics is imposed on the isotherm itself, it often enters as a
penalty. A network for hydrogen sorption adds monotonicity as a weighted loss term and reports \\V{l02_sat}{98.6}\\%
monotonicity satisfaction, so \\V{l02_viol}{1.4}\\% of held-out cases violate it; its van't Hoff temperature dependence
enters through input features, not through the structure of the model\\cite{nooraiepour2026}. A penalty-trained
network is not provably monotone; monotonicity can only be certified afterwards\\cite{liu2020cert}, unless the
architecture builds it in\\cite{wehenkel2019,you2017}; physics-guided architectures hard-code physical
constraints in the same way in lake-temperature models\\cite{daw2020}.

A different construction is possible. The grand (immersion) potential of the adsorbed phase,
$\\Omega = -RT\\int n\\,\\mathrm{d}\\ln p$, gives the isotherm through its derivative with respect to $\\ln p$,
$n = -(\\partial\\Omega/\\partial\\ln p)/RT$\\cite{myers2002,coudert2008}. A model can be written for this one scalar, or
for its reduced form $\\psi = -\\Omega/RT$ (the reduced spreading pressure, so that $n = \\partial\\psi/\\partial\\ln p$), as a
function of $\\ln p$ and $T$. If it is convex in $\\ln p$, the isotherm is monotone for every parameter value; input-convex
networks give convexity by construction\\cite{amos2017}, and so does a positive mixture of Langmuir and cooperative
terms written as the derivative of a sum of softplus functions. A potential linear in $p$ at low pressure gives a
finite, non-zero Henry slope, which a Sips term with an exponent other than one lacks\\cite{siperstein2021}. The
isosteric heat then follows by Clausius--Clapeyron from second derivatives of the same function and is finite wherever
$\\mathrm{d}q/\\mathrm{d}\\ln p$ is positive. Neighboring fields already build thermodynamic structure into learned
models this way: a learned free energy gives fluid properties with exact Maxwell relations\\cite{rosenberger2022};
networks for the excess Gibbs energy of mixtures replaced a Gibbs--Duhem penalty\\cite{rittig2023} by
construction\\cite{rittig2024,specht2024} and obtain the excess enthalpy from its temperature derivative through the
Gibbs--Helmholtz relation\\cite{hoffmann2026}; graph models with a Gibbs--Helmholtz form of the temperature dependence
built into their output predict activity coefficients at infinite dilution\\cite{sanchezmedina2023,wang2026jcim}; and a
learned density functional has produced an isotherm of a Lennard-Jones fluid in a model pore\\cite{cheng2026}. In the
sources we searched we found no test of hard against penalty constraints for the temperature extrapolation of measured
water isotherms.

Hard constraints make a model admissible, but not necessarily accurate. In chemistry, recent comparisons point in
different directions. For phase-transition enthalpies, the error of the predicted sublimation enthalpy rose by more
than \\V{l47_err}{10}~kJ\\,mol$^{-1}$ under a hard thermodynamic constraint, while a soft constraint kept the
accuracy\\cite{leenhouts2025}. On experimental vapor--liquid equilibria related by the Clapeyron equation, a hard
constraint matched a soft one for the vapor pressure and vapor volume, though not for the liquid volume or the
enthalpy of vaporization, at far higher thermodynamic consistency; an augmented Lagrangian improved the soft
constraint's consistency over a fixed penalty weight\\cite{pavsek2026}. In predicting hydrogen crossover in water
electrolysers, a network built on Henry's, Fick's and Faraday's laws extrapolated in pressure better than a
network with soft physics constraints\\cite{kim2026apen}. Without constraints, symbolic regression fits stepped water
isotherms measured at one or more temperatures\\cite{haghpanah2023}; with zero uptake at zero pressure, a finite Henry
slope and monotonicity imposed as hard constraints it stalled, and it could improve when they were soft, depending on
the data set, while checking the constraints raised the computational cost about tenfold\\cite{fox2024}. For a neural
interatomic potential, an exact atomization-energy constraint built into the architecture improved some tasks and
worsened none\\cite{zhang2025jcim}. Two parts of the construction can also act separately: the shape constraint fixes
monotonicity and the Henry limit, while the temperature structure (a van't Hoff affinity per term, a free dependence on
$\\C{1}/T$, or a characteristic curve) decides how the isotherm moves between temperatures. The open question is which
of the two, if either, makes extrapolation in temperature better than penalties, generic networks and classical
models. A null answer would be as useful as a positive one, provided it can be told apart from an inconclusive one.
Hard constraints restrict the function class and cannot lower the attainable training loss; if they buy admissible
isotherms at no accuracy cost, a modeler can adopt them for the guarantee alone, and if a classical model extrapolates
as well, a learned model has to justify itself by something other than accuracy. A test that can say this needs a
margin, fixed in advance, within which two models count as equivalent.

The present study therefore asks whether hard shape constraints make the temperature extrapolation of measured
water isotherms better than penalties, generic networks and classical models. It does so in a pre-registered
factorial design that crosses the shape constraint (none, penalty or hard) with the temperature structure (free in
$\\C{1}/T$, van't Hoff per term, or a temperature-invariant characteristic curve). The reference model, P, is the cell
with hard constraints and van't Hoff terms: a positive mixture of Langmuir and cooperative terms written as the
derivative of one convex potential, fitted to each material. It is compared with its penalty and unconstrained twins,
the hard-constrained cells of the other two temperature structures, a generic neural network and a dual-site Sips
model with van't Hoff affinities. The data are \\V{n_conf}{13} real sets of water isotherms measured at
\\W{min_T_word}{three} or more temperatures, \\V{n_mof}{5} on MOFs and \\V{n_cof}{8} on COFs. Each model predicts a
material's highest and lowest temperatures from the others, \\V{step_lo}{5} to \\V{step_hi}{25}~K beyond the nearest
training temperature, shorter steps than the swings of the cycles above (Limitations). The design, tests and words of
every verdict were fixed before any confirmatory fit, including words for a classical model that wins and for models
equivalent within \\V{sesoi_pct}{25}\\%. Every defect found in the design, code or data is recorded in a public
correction ledger. None of the \\V{n_conf}{13} materials has a calorimetric water heat, so the heat is tested on
synthetic truths with exact heats, built on each material's own temperatures and pressures.

The study makes four contributions.
\\begin{enumerate}
\\item A benchmark protocol for constraint strategies in learned models of scientific data, applied here to measured
water isotherms: a pre-registered factorial design; synthetic worlds (simulated data sets with known truths) on which
each verdict's ability to fail was checked before the confirmatory fits, with the result reported where it could not
(one comparison was made descriptive because it could not fail, no world produced a penalty win for the primary
comparison, and missed expectations are reported); the power at the margin; scoring by the frozen analysis code and by
a second scorer written separately from the frozen text; and a public record of every deviation.
\\item A pre-registered admissibility result: the hard constraints exclude shape violations by construction, whereas
the penalty left them in \\V{h3_vpen}{9} of \\V{h3_fits}{26} extrapolations at its accuracy-tuned weight. In post hoc
refits, a monotonicity weight $\\C{10}^{\\V{vw_e3}{6}}$ times heavier removed them, but that weight was found by looking at
the confirmatory materials; the weight a rule chose on the development materials left \\V{vw_sel_in}{4}.
\\item A pre-registered, inconclusive accuracy comparison of the hard constraints with the penalty (error ratio
\\V{h1b_R}{1.10}, \\V{h1b_lo}{0.93} to \\V{h1b_hi}{1.65}): no cost was detected, but a cost larger than the margin could
not be excluded.
\\item Descriptive and exploratory evidence that points to the temperature dependence as the next thing to
constrain: P's heats, whose sign is not constrained, left the range \\V{qst_lo}{0} to \\V{qst_hi}{150}~kJ\\,mol$^{-1}$ in
\\V{h3q_p_any}{14} of \\V{h3_fits}{26} extrapolations (\\V{h3q_p_neg}{10} with negative values), positive heats removed its
worst failure (post hoc), the characteristic curves had the lowest median errors (descriptive) and a classical
isostere extrapolation could not be told apart from P (post hoc).
\\end{enumerate}
P serves as the reference construction for this comparison, not as a model proposed to extrapolate better. Beyond
water sorbents, the study is a template for testing a constraint strategy: a margin and verdict words fixed in
advance, synthetic worlds that show which verdicts can fail, a second scorer written separately, and admissibility
counted on a grid finer than the penalty's collocation points. The Discussion turns the results into six practices for
anyone who builds or evaluates a learned model fitted to few conditions.

""")

# ------------------------------------------------------------------ Results
sub("T8 (no 'free in sign' in the front half)", """P's heats, free in sign, left the
range \\V{qst_lo}{0}""", """P's heats, whose sign is not constrained, left the
range \\V{qst_lo}{0}""")
sub("S40 (one name per set: development materials)", """Hyperparameters were chosen beforehand on \\W{n_dev_word_l}{four} development materials
that are not among the \\V{n_conf}{13} confirmatory ones (Methods).""",
"""Hyperparameters were chosen beforehand on \\W{n_dev_word_l}{four} development materials, used only for tuning and not
among the \\V{n_conf}{13} confirmatory materials (Methods).""")
sub("M6 D4 (E in % of q_ref everywhere)", """divided
by $\\qref$, the material's largest measured uptake up to $\\pss = \\V{rule2_cut}{0.90}$; differences""",
"""divided
by $\\qref$, the material's largest measured uptake up to $\\pss = \\V{rule2_cut}{0.90}$, and is given in \\% of $\\qref$
throughout; differences""")
sub("S3 (seeds and failed fits)", """Every fit was started from \\V{n_seeds_run}{5} seeds, and
\\W{n_failed}{zero} fits failed.""", """Every fit was started from \\V{n_seeds_run}{5} seeds; the number of
failed fits was \\W{n_failed}{zero}.""")
sub("S3 (label scheme in the Table 1 caption)", "\\caption{Models and labels (definitions in Note~S\\snote{4}).}",
"""\\caption{Models and labels (definitions in Note~S\\snote{4}). The letter gives the temperature structure (F, free in
$\\C{1}/T$; V, van't Hoff per term; A, characteristic curve in the adsorption potential $A$) and the suffix the shape
constraint; P is the hard van't Hoff cell (V-hard).}""")
sub("S4 (what the Holm p tests)", """\\V{h1b_hi}{1.65}; Holm-adjusted $p = \\V{h1b_padj}{0.76}$). The pre-registered""",
"""\\V{h1b_hi}{1.65}; Holm-adjusted $p = \\V{h1b_padj}{0.76}$ for the two-sided test of equal accuracy). The pre-registered""")
sub("S5 (what varies in the power range)", """(Note~S\\snote{1}); at that spread the criterion would have been met with probability \\V{ni_power_n}{0.51} to
\\V{ni_power_t}{0.74} if the two models were equally accurate.""",
"""(Note~S\\snote{1}); at that spread, had the two models been equally accurate, the criterion would have been met with
probability \\V{ni_power_n}{0.51} if the per-material differences were normal and \\V{ni_power_t}{0.74} if they were
heavy-tailed (Student $t$, Note~S\\snote{1}).""")
sub("S4 (identical Holm values explained)", """All four Holm-adjusted $p$ values were
\\V{h1e_padj}{0.76}, and each verdict reads ``inconclusive at this sample size''.""",
"""All four Holm-adjusted $p$ values were
\\V{h1e_padj}{0.76}, because Holm's step-down procedure never lets an adjusted value fall below an earlier one: the
smallest unadjusted value, \\V{h1_p_lo}{0.19}, times \\W{n_holm_word}{four} sets the level for all (unadjusted
\\V{h1_p_lo}{0.19} to \\V{h1_p_hi}{0.41}). Each verdict reads ``inconclusive at this sample size''.""")
sub("S6 (one denominator)", """the largest ratio in every comparison (Table~S2). On the other materials the
ratios scatter about one: P was more accurate than V-pen on \\V{h1b_nneg}{6} of the \\V{n_conf}{13} materials, than
F-none on \\V{h1d_nneg}{8}, than C1 on \\V{h1e_nneg}{6} and than A-hard on \\V{h1c_nneg}{5}.""",
"""the largest ratio in every comparison (Table~S2). Without it the ratios scatter about one. Over all
\\V{n_conf}{13} materials, P was more accurate than V-pen on \\V{h1b_nneg}{6}, than F-none on \\V{h1d_nneg}{8}, than C1
on \\V{h1e_nneg}{6} and than A-hard on \\V{h1c_nneg}{5}.""")
sub("S7 (subgroup estimates hedged)", """The characteristic curve did much better relative to P on the
COFs ($R = \\V{cls_h1c_cof}{2.67}$) than on the MOFs (\\V{cls_h1c_mof}{0.69}), and the generic network and C1 were also
relatively better on the COFs (Table~S7).""",
"""Relative to P, the characteristic curve was more accurate on the
COFs ($R = \\V{cls_h1c_cof}{2.67}$) than on the MOFs (\\V{cls_h1c_mof}{0.69}), and the generic network and C1 were also
relatively more accurate on the COFs (Table~S7); these subgroup estimates have no intervals, and class is confounded
with source paper.""")
sub("T15 T18 (hyphenation; one term for the temperature structure)", """The descriptive comparison with the free temperature network F-hard, which shares P's shape constraints but has
no temperature law, favored P""", """The descriptive comparison with the free-temperature network F-hard, which shares P's shape constraints but has
no temperature structure, favored P""")
sub("T18", """so it is reported as a description and not as a test of the temperature law.""",
"""so it is reported as a description and not as a test of the temperature structure.""")

block("S8 S9 S10 T10 (H3 paragraph tightened)", "No extrapolation fit of P, F-hard, A-hard or C1 had a shape violation inside the domain",
"Because one weight multiplies both of V-pen's penalties",
"""No extrapolation fit of P, F-hard, A-hard or C1 violated the shape inside the H3 domain (from \\V{col_dt}{15}~K below the
lowest to \\V{col_dt}{15}~K above the highest measured temperature, up to \\V{col_top}{0.9}~$p_{\\mathrm{sat}}$;
\\V{h3_p}{0} of \\V{h3_fits}{26} each, upper \\V{ci_main}{95}\\% bound \\V{h3_none_up}{0.13}; Fig.~\\ref{fig:verdicts}b), and
P, F-hard, A-hard and P-K had no decreasing or negative point anywhere on the evaluation grid
(\\V{h3_hard_strict}{0}). These zeros are guaranteed by construction (for C1, a positive sum of increasing terms), so
the test lies in the models without hard constraints. The penalty model V-pen
violated in \\V{h3_vpen}{9} of \\V{h3_fits}{26} fits (Wilson interval \\V{h3_vpen_wlo}{0.19} to \\V{h3_vpen_whi}{0.54}; an
example in Fig.~\\ref{fig:examples}c), no fewer than the unpenalized V-none (\\V{h3_vnone}{8} of \\V{h3_fits}{26}). The
pre-registered prediction, at least one violating fit for V-pen and none for P, was therefore met. It is a low bar,
since P's zero is guaranteed by construction; the informative quantity is V-pen's rate, whose pre-registered words read
`violates in some fits; whether the rate reaches \\V{h3_thr_pct}{20}\\% is uncertain'. The penalty halved the violations
of the free network (F-pen \\V{h3_fpen}{13} against \\V{h3_fnone}{26} for F-none) but did not reduce them for the
characteristic curve (A-pen \\V{h3_apen}{16} against \\V{h3_anone}{15} for A-none) or the van't Hoff function, and the
relative-pressure network F-rel violated in \\V{h3_frel}{22}. With no tolerance and over the whole grid, V-pen had
\\V{h3_vpen_strict}{11} violating fits (Table~S3). The penalties acted only within \\V{col_dt}{15}~K of the training
temperatures, whereas the H3 domain extends \\V{col_dt}{15}~K beyond the held-out temperature (Methods), so a violation
could lie where no penalty acted. Exact refits of the reported seeds (post hoc, \\V{x9_n}{156} refits) showed that this
did not explain them: every violating fit of V-pen (\\V{x9_vp_col}{9}; \\W{x9_vp_strip}{zero} only beyond the penalized
range) and of V-none (\\V{x9_vn_col}{8}) violated inside the penalized range, and only \\W{x9_fp_strip}{one} fit of
F-pen, \\W{x9_ap_strip}{one} of A-pen and \\W{x9_fn_strip}{one} of F-none violated only beyond it.

""")
sub("T10 (redundant parenthesis removed)", """at the heaviest weight none remained either on the rest of the evaluation grid, which reaches
\\V{band_K}{20}~K beyond the measured temperatures (\\V{vw_out3}{0}).""",
"""at the heaviest weight none remained either on the rest of the evaluation grid, which reaches
\\V{band_K}{20}~K beyond the measured temperatures.""")
sub("S40 (confirmatory materials)", """The weight that removed the violations was thus found on the test materials
themselves.""", """The weight that removed the violations was thus found on the confirmatory materials
themselves.""")
sub("S11 T11 (time stamps unpacked; no '0, 0 and 0')", """Second, the weight was chosen without them, by a rule written in the ledger after the verdicts and after the refits above, so with their confirmatory counts
known, but before the development fits: the smallest grid weight with no violation on the \\W{n_dev_word_l}{four} development materials. At
the tuned weight \\V{vw_dev_v0}{2} of the \\V{vw_dev_fits}{8} development extrapolations had violated (pre-freeze
development check); at the grid weights none did (\\V{vw_dev_v1}{0}, \\V{vw_dev_v2}{0} and \\V{vw_dev_v3}{0}), so the
rule""", """Second, the weight was chosen without the confirmatory materials, by a rule fixed before the development fits: the
smallest grid weight with no violation on the \\W{n_dev_word_l}{four} development materials. The rule was written
after the verdicts and the refits above, when the confirmatory counts at each grid weight were known. At the tuned
weight \\V{vw_dev_v0}{2} of the \\V{vw_dev_fits}{8} development extrapolations had violated (pre-freeze development
check); at every grid weight none did (Table~S9), so the rule""")

block("M4 M5 S12 S13 S14 S39 (heat-range paragraph: arithmetic stated, heats above 150 framed as no model defect; X-10, held-out-T window and loading details moved to ESI Note S6)",
"The shape constraints do not cover the heat's sign, and the pre-registered count", "\\begin{figure}[tbp]\n\\centering\n\\makebox[\\linewidth]{\\includegraphics{figures/fig_examples.pdf}}",
"""The shape constraints do not cover the heat's sign, and the pre-registered count of heats outside
\\V{qst_lo}{0} to \\V{qst_hi}{150}~kJ\\,mol$^{-1}$ shows it. The count is taken over the whole evaluation grid, which
reaches \\V{band_K}{20}~K beyond the measured temperatures; the H3 domain is the part from \\V{col_dt}{15}~K below the
lowest to \\V{col_dt}{15}~K above the highest measured temperature and up to \\V{col_top}{0.9}~$p_{\\mathrm{sat}}$
(Methods). P's heat was never undefined, but \\V{h3q_p_any}{14} of its \\V{h3_fits}{26} extrapolation fits had grid
points with heats outside \\V{qst_lo}{0} to \\V{qst_hi}{150}~kJ\\,mol$^{-1}$ (split by domain and sign post hoc:
\\V{h3q_p_in}{13} inside the H3 domain): \\V{h3q_p_neg}{10} with negative heats (\\V{h3q_p_negin}{9} of them inside the
H3 domain) and \\V{h3q_p_high}{6} with heats above \\V{qst_hi}{150}~kJ\\,mol$^{-1}$, \\V{h3q_p_both}{2} of them with both.
The negative heats are the diagnostic part of this count. A heat above \\V{qst_hi}{150}~kJ\\,mol$^{-1}$ near saturation
is not by itself a defect of the model: for a term whose capacity falls with temperature the Clausius--Clapeyron heat
contains $RT^{2}\\alpha_k q_k/(\\partial q/\\partial s)$, with $q_k = c_k\\sigma(g_k(s-\\theta_k))$ the uptake of that term
(Methods), and this term grows without bound as the isotherm flattens, as the pre-registration anticipated. The exact
heat of a synthetic truth with capacity loss does the same: it exceeded \\V{qst_hi}{150}~kJ\\,mol$^{-1}$ on the grid for
\\V{x10_tc_n}{8} of the \\V{n_conf}{13} materials, always at loadings of at least \\V{x10_tc_qrel}{0.73}~$\\qref$
(post hoc; Note~S\\snote{6}). The free-temperature network F-hard, which shares P's shape constraints, had
\\V{h3q_fhard_any}{23} fits with heats out of range. V-pen and V-none had similar counts (\\V{h3q_vp_any}{12} and
\\V{h3q_vn_any}{15} fits) and, in addition, undefined heats where their isotherms decreased (\\V{h3q_vp_und}{11} and
\\V{h3q_vn_und}{8} fits); C1 had \\V{h3q_c1_any}{2} such fits and A-hard none, because its heat is the vaporization
enthalpy plus a positive adsorption potential. In P the heats $Q_k$ and the capacity temperature coefficients $\\alpha_k$
are not constrained in sign: \\V{h3q_p_nega}{24} of its fits had a term whose capacity rises with temperature
($\\alpha_k < \\C{0}$) and \\V{h3q_p_negq}{6} a term with a negative heat (refits of the reported seeds, post hoc). At the
held-out temperature, inside the loading window of the synthetic heat test, P's heat left the range in \\V{hw_p}{5} of
\\V{h3_fits}{26} extrapolations, and A-hard's and C1's in none (post hoc; Note~S\\snote{6}). Fig.~\\ref{fig:examples}a
shows a typical extrapolation. In P's worst fit (COF-SO\\ID{\\textsubscript{3}}H, E-high; Fig.~\\ref{fig:examples}b), the
reported seed has a term with a negative heat and a capacity rising with temperature, and its heat is negative over
almost the whole loading window, while V-pen, A-hard, C1 and the exploratory P-sign stay inside the range
(Fig.~\\ref{fig:examples}d). In Fig.~\\ref{fig:examples}b, A-hard and F-none do not pass through the origin (the
characteristic curve and the free network have no Henry limit), and A-hard rises steeply near saturation, where the
adsorption potential goes to zero.

""")

block("M6 D4 T21 (Fig. 3 caption: E in %, shorter)", "\\caption{\\textbf{Example extrapolations at the held-out temperature}", "\\label{fig:examples}",
"""\\caption{\\textbf{Example extrapolations at the held-out temperature} (exact refits of the reported seeds; the
figure and P-sign were made after the verdicts). Points, the measured held-out isotherm; curves, the models'
predictions, with each fit's error $E$ in the legend as a fraction of $\\qref$ (multiply by \\C{100} for \\%). \\textbf{a}, The material whose error for P in
E-high is closest to P's median error in that task. \\textbf{b}, COF-SO\\ID{\\textsubscript{3}}H in E-high, P's largest
error; dotted black with open circles, the exploratory variant P-sign (heats positive, capacities not rising with
temperature). The uptake axis is clipped: P reaches \\V{so3h_p_q09}{144}~mol\\,kg$^{-1}$ at $\\pss = \\V{rule2_cut}{0.90}$,
against at most \\V{so3h_qobs_max}{15} measured. \\textbf{c}, The V-pen fit whose held-out isotherm falls most below the
highest uptake it reached at lower pressure. \\textbf{d}, Isosteric heat against uptake at the held-out temperature for
the fit of panel b; shading, the range \\V{qst_lo}{0} to \\V{qst_hi}{150}~kJ\\,mol$^{-1}$ of the pre-registered count;
dotted lines, the loading window \\V{h2_win_lo}{0.1} to \\V{h2_win_hi}{0.9}~$\\qref$ of the synthetic heat test.}
""")

block("S15 S16 S17 T12 (H2 paragraphs)", "The \\W{n_h2_word}{fifteen} heat tests compare P with V-pen, A-hard and F-none on each truth family",
"\\begin{figure}[tbp]\n\\centering\n\\makebox[\\linewidth]{\\includegraphics{figures/fig_heat.pdf}}",
"""The \\W{n_h2_word}{fifteen} heat tests compare P with V-pen, A-hard and F-none on each of \\W{n_truth_word}{five}
truth families with exact heats (Methods, Note~S\\snote{2}), sampled on the confirmatory materials' own temperatures and
pressures, with no direction predicted (Fig.~\\ref{fig:heat} and Table~S5). P returned a heat in every task
(\\W{h2_p_fail}{zero} failed tasks), whereas the unconstrained network failed \\V{h2_fn_rec_fail}{28} of its
\\V{h2_rec_per_cell}{130} tasks (a task fails if a compared heat is undefined, if fewer than \\V{h2_min_states}{3}
states fall in the loading window, or if the truth cannot reach the model's loading; Methods). Over the tasks that did
not fail, the median root-mean-square heat error was \\V{h2_med_p}{0.73}~kJ\\,mol$^{-1}$ for P, \\V{h2_med_vp}{0.70} for
V-pen, \\V{h2_med_ah_2sf}{3.1} for A-hard and \\V{h2_med_fn}{9.9} for F-none. Three of the five truth families lie inside
or next to P's function class and one inside A-hard's, so these pooled medians reflect the benchmark design as much as
the models. The pre-registered secondary metric, which compares the heats at the same held-out state instead of the
same loading, gave the same verdict words in \\V{h2s_agree}{13} of the \\W{n_h2_word}{fifteen} tests (Table~S5).

Against F-none, P's heat error was smaller in every family, with ratios $R = \\V{h2_fn_min}{0.007}$ to
\\V{h2_fn_max}{0.056} (failed tasks ranked worst). Against A-hard it was smaller in the four families outside the
characteristic-curve family ($R = \\V{h2_ah_min}{0.023}$ to \\V{h2_ah_max}{0.41}); on the Dubinin--Astakhov truth,
which lies inside A-hard's family and whose heat is exactly $L(T) + A$ (Methods), A-hard was far better
($R = \\V{h2_da_ah_r}{114}$). Against the penalty model the differences were small (verdict words follow
Table~\\ref{tab:verdicts}): P was better on the strong-site family ($R = \\V{h2_hs_vp}{0.66}$, \\V{h2_hs_vp_lo}{0.53} to
\\V{h2_hs_vp_hi}{0.84}), differed from it, with the size of the difference uncertain, on the two-site family with a heat
capacity ($R = \\V{h2_ks_vp}{0.83}$, \\V{h2_ks_vp_lo}{0.74} to \\V{h2_ks_vp_hi}{0.98}), and was equivalent to it on the
Dubinin--Astakhov family ($R = \\V{h2_da_vp}{0.98}$, \\V{h2_da_vp_lo}{0.77} to \\V{h2_da_vp_hi}{1.21}); on the
Fowler--Guggenheim and capacity-loss families the comparison was inconclusive, and V-pen's heat failed on
\\W{h2_vp_fg_fail}{three} materials of the Fowler--Guggenheim family.

""")

block("T21 (Fig. 4 caption shortened; family abbreviations in words)", "\\caption{\\textbf{Isosteric heat on synthetic truths (H2).}", "\\label{fig:heat}",
"""\\caption{\\textbf{Isosteric heat on synthetic truths (H2).} Ratio of the root-mean-square error of the heat at matched
loading, P over the comparator (log scale; below one, P is closer to the exact heat), for each of the
\\W{n_truth_word}{five} truth families: Hodges--Lehmann estimate with exact \\V{ci_main}{95}\\% (thin) and
\\V{ci_aux}{90}\\% (thick) intervals over the \\V{n_conf}{13} materials; dots, single materials (a failed task is ranked
worst); ``failed: $n$'', the number of materials with at least one failed task; shading and dotted lines,
\\V{sesoi_lo}{0.8} to \\V{sesoi_hi}{1.25}. KS, two sites with a heat capacity; DA, Dubinin--Astakhov; FG,
Fowler--Guggenheim; HS, strong hydrophilic sites; TC, capacity falling with temperature (Note~S\\snote{2}). Families
inside or next to a model's class favour that model by design: KS, HS and TC lie inside or next to P's class, DA inside
A-hard's, FG inside neither. Verdict words are Holm-adjusted over the \\W{n_h2_word}{fifteen} tests. \\textbf{a}, against
V-pen; \\textbf{b}, against A-hard; \\textbf{c}, against F-none.}
""")

sub("T9 (one label for the subsection)", """\\subsection{Descriptive and exploratory analyses}

\\subsubsection*{Absolute errors}
""", """\\subsection{Descriptive and exploratory analyses}

Everything in this section is descriptive or was specified after the verdicts; the first sentence of each part says
which.

\\subsubsection*{Absolute errors}
""")
sub("S18 (no over-read of a null)", """The per-material differences did not grow with the distance of the held-out temperature from the training
temperatures (Spearman correlations \\V{rho_lo}{-0.16} to \\V{rho_hi}{0.26} across the four comparisons).""",
"""The per-material differences showed no clear trend with the distance of the held-out temperature from the training
temperatures (Spearman correlations \\V{rho_lo}{-0.16} to \\V{rho_hi}{0.26} across the four comparisons,
$n = \\V{n_conf}{13}$).""")
block("S19 S36 M6 D4 (seed spread: one parse, E in %, underspecification named)", "The five seeds of a fit usually agreed", "\\subsubsection*{Exploratory checks of the primary comparison}",
"""The five seeds of a fit usually agreed: the median range of $\\log_{10} E$ over seeds was
\\V{seed_p}{0.04} decades for P, \\V{seed_vh_lo}{0.01} to \\V{seed_vh_hi}{0.13} for the other van't Hoff and
characteristic-curve models (V-pen, V-none, A-hard, A-pen, A-none and C1), and \\V{seed_f_lo}{0.18} to
\\V{seed_f_hi}{0.67} for the free networks (Table~S4). The exceptions are informative. For P on
COF-SO\\ID{\\textsubscript{3}}H in E-high, the five seeds reached training losses within \\V{so3h_loss_spread}{9}\\% of each
other (refits, post hoc) and gave held-out errors from \\V{sulfo_seed_lo_pct}{3.5}\\% to \\V{sulfo_seed_hi_pct}{770}\\% of
$\\qref$; the pre-registered rule, the lowest training loss, selected a seed with $E = \\V{sulfo_sel_pct}{404}\\%$. That seed
has a term with a negative heat ($Q_k = \\V{so3h_q}{-129}$~kJ\\,mol$^{-1}$) and a capacity rising with temperature
($\\alpha_k = \\V{so3h_a}{-0.043}$~K$^{-1}$), so its predicted uptake grows when the temperature is raised beyond the
training range (Fig.~\\ref{fig:examples}b). Across P's \\V{h3_fits}{26} extrapolation fits the rule selected the seed
with the best held-out error \\V{seed_p_best}{6} times and the worst \\V{seed_p_worst}{9} times, no better than chance;
for P, with two training temperatures, the training loss did not identify the temperature dependence, an instance of
underspecification, in which fits of equal quality on the training data differ where they are used\\cite{damour2022}.

""")
block("S21 S22 (equivalence vs non-inferiority; unadjusted interval vs Holm)", "The H1 comparisons were repeated on the \\W{sv_n}{seven} pre-registered",
"\\subsubsection*{Comparison with a calorimetric heat}",
"""The H1 comparisons were repeated on the \\W{sv_n}{seven} pre-registered
data set variants (Table~S6). The ratio against V-pen stayed between \\V{sv_h1b_rlo}{0.97} and
\\V{sv_h1b_rhi}{1.19}; its verdict was inconclusive in \\W{sv_h1b_inc}{five} variants and equivalent in
\\W{sv_h1b_eq}{two}, and the non-inferiority bound fell below \\V{sesoi_hi}{1.25} in \\W{sv_ni_met}{one} (equivalence uses
the \\V{ci_aux}{90}\\% interval and non-inferiority the upper \\V{ci_main}{95}\\% bound, so a variant can be equivalent
without meeting non-inferiority; Table~\\ref{tab:verdicts}): without the coverage rule, which admits \\V{sv_none_n}{23}
materials including isotherms with occluded markers, the ratio was $R = \\V{sv_none_h1b}{1.05}$ (\\V{sv_none_h1b_lo}{0.97}
to \\V{sv_none_h1b_hi}{1.20}). In the same variant P extrapolated better than F-none ($R = \\V{sv_none_h1d}{0.59}$,
Holm-adjusted $p = \\V{sv_none_h1d_p}{0.012}$), and the comparison with the characteristic curve remained inconclusive
after the Holm correction ($R = \\V{sv_none_h1c}{1.52}$, unadjusted interval \\V{sv_none_h1c_lo}{1.06} to
\\V{sv_none_h1c_hi}{2.19}, which excludes one; Holm-adjusted $p = \\V{sv_none_h1c_p}{0.064}$). Shifting every digitized
isotherm by the largest measured systematic digitization error changed no verdict except that against F-none in one of
the two perturbed copies, where it read ``P extrapolates better''.

""")
block("S23 S39 (MOF-801 paragraph halved; scope of the search stated)", "For MOF-801, the one material with multi-temperature isotherms and a", "\\section{Discussion}",
"""For MOF-801, the only material our search found with both multi-temperature water isotherms and a calorimetric water
heat (an integral value of \\V{mof_dsc}{53.3}~kJ\\,mol$^{-1}$ at \\V{mof_T}{30}~\\textdegree C\\cite{kim2016}), each of
the five models of the pre-registered descriptive check (P, V-pen, A-hard, F-none and C1), fitted to its
\\W{mof_nT}{five} temperatures, gave a heat between \\V{mof_lo}{48.5} and \\V{mof_hi}{54.1}~kJ\\,mol$^{-1}$ in the
loading window of the measurement (P, \\V{mof_p}{51.0}). One integral value cannot rank the models, and the isotherms,
from a different study and sample than the calorimetric value\\cite{kim2018}, have fewer points than the inclusion rule
requires (Note~S\\snote{6}).

\\subsubsection*{Position of the uptake step}

Declared in advance, with its script written after the verdicts (descriptive): over \\V{step_n}{156} refitted
extrapolation fits, the structured models had similar median errors in the relative pressure of the uptake step at the
held-out temperature (\\V{step_vp}{0.011} to \\V{step_p}{0.014}), and the free-temperature networks larger ones
(\\V{step_fn}{0.028} and \\V{step_fh}{0.059}; Note~S\\snote{6}).

""")

# ------------------------------------------------------------------ Discussion
block("S25 S40 T19 D7 (first Discussion paragraph without repetition; Paper 1 cited where it fits)", "\\subsection{Shape constraints and penalties}", "\\subsection{Temperature dependence and the sign of the heat}",
"""\\subsection{Shape constraints and penalties}

The hard models never produced a decreasing or negative isotherm, as their construction guarantees, so the informative
half of the test is the penalty model. At the weight chosen for accuracy on the development materials
($\\lambda = \\V{lam_vpen}{0.001}$), V-pen violated in \\V{h3_vpen}{9} of \\V{h3_fits}{26} fits, no fewer than the same
function with no penalty (\\V{h3_vnone}{8}); as pre-registered, this is a statement about V-pen at that weight. The
post hoc refits show what a penalty needs and why it is hard to arrange: a weight $\\C{10}^{\\V{vw_e3}{6}}$ times heavier
removed every counted violation without a clear change in the error ratio, but only a weight found on the confirmatory
materials did so, and the weight chosen on the development materials, where it removed all violations
(\\V{vw_dev_v0}{2} of \\V{vw_dev_fits}{8} at the tuned weight, none at the chosen one), left \\V{vw_sel_in}{4} of
\\V{h3_fits}{26} on the confirmatory materials. A weight that is clean on the tuning materials need not be clean on new
ones; in surrogates of MOF water-adsorption beds, a physics-residual penalty likewise helped transfer at a small weight
and hurt at larger ones\\cite{batayhi2026}. A penalty also acts only at its collocation points: at the heaviest weight
\\V{vw_strict3}{5} fits kept sub-tolerance violations, \\V{vw_zero3}{2} of them with the penalty exactly zero there. A
hard constraint makes the property independent of these choices. Here it raised the training loss by a median factor
of \\V{trainloss_ratio}{2.3} over the unconstrained function without a clear change in extrapolation error; the accuracy
comparison stays inconclusive, with a cost of up to \\V{h1b_cost_pct}{65}\\% not excluded. For a process model that
integrates an isotherm over a temperature swing, a non-monotone stretch can make an adsorber appear to release water on
loading, an error that only a dedicated check would reveal. The classical isostere extrapolation shows that the problem
is not peculiar to learned models: its isosteres crossed in \\V{iso_fold}{15} of \\V{h3_fits}{26} extrapolations.

""")
sub("S14 (capacity temperature coefficient named)", """P's heats $Q_k$ and expansion coefficients $\\alpha_k$ were free in sign, and in""",
"""P's heats $Q_k$ and capacity temperature coefficients $\\alpha_k$ were free in sign, and in""")
sub("M6 D4 (E in %)", """same sign freedom; on that fit their reported seeds happened to extrapolate well (V-pen, $E = \\V{vp_so3h}{0.034}$).""",
"""same sign freedom; on that fit their reported seeds happened to extrapolate well (V-pen, $E = \\V{vp_so3h_pct}{3.4}\\%$).
In \\V{h3q_p_nega}{24} of its \\V{h3_fits}{26} extrapolation fits, P used at least one term whose capacity rises with
temperature, the behavior that P-sign excludes; two training temperatures did not rule it out.""")
sub("S26 A1 (scope of the sign constraints; the opposite published choice)", """For water, whose adsorption is exothermic, $Q_k > \\C{0}$ and $\\alpha_k \\ge \\C{0}$ are natural constraints that P
lacks; with both, every term's affinity and capacity fall with temperature, so the heat is positive by construction.""",
"""For water in rigid frameworks, whose adsorption is exothermic, $Q_k > \\C{0}$ and $\\alpha_k \\ge \\C{0}$ are natural
constraints that P lacks; with both, every term's affinity and capacity fall with temperature, so the heat is positive
by construction. A recent sorption model makes the opposite choice and keeps its thermodynamic constraints as
penalties, with the temperature dependence entering through input features\\cite{nooraiepour2026}; here, two training
temperatures did not fix the sign of P's temperature dependence, and the wrong sign gave the worst extrapolation
(post hoc).""")
block("M6 D4 S27 (P-sign: E in %; unanalysed explanation removed)", "seed; post hoc, Methods), the COF-SO\\ID{\\textsubscript{3}}H extrapolation fell from",
"Its error relative to P (P-sign's error over P's",
"""seed; post hoc, Methods), the COF-SO\\ID{\\textsubscript{3}}H extrapolation fell from $E = \\V{sulfo_sel_pct}{404}\\%$ to
\\V{ps_so3h_pct}{5.6}\\%, with all five seeds between \\V{ps_so3h_lo_pct}{5.6}\\% and \\V{ps_so3h_hi_pct}{17}\\%. P-sign was
not better everywhere: on COF-482-hydrazide in E-high its error was \\V{ps_482_pct}{60}\\% against \\V{p_482_pct}{9.3}\\% for
P, and \\V{ps_high}{8} of its \\V{ps_fits}{26} extrapolations still had heats above \\V{qst_hi}{150}~kJ\\,mol$^{-1}$
somewhere on the grid (where on the grid was not analyzed). """)
sub("S14", """In \\V{ps_alpha0}{131} of its \\V{ps_alpha_n}{156} expansion coefficients""", """In \\V{ps_alpha0}{131} of its \\V{ps_alpha_n}{156} capacity temperature coefficients""")
sub("S14", """so the variant behaved mostly as P with positive heats and no expansion
term.""", """so the variant behaved mostly as P with positive heats and capacities independent of temperature.""")
block("S31 B5? no; S41 T20 (characteristic curve reconciled; monotone envelope defined)", "Its isosteres, however, crossed by more than the counting tolerance in",
"\\subsection{Isosteric heat}",
"""Its isosteres, however, crossed by more than the counting tolerance in \\V{iso_fold}{15} of \\V{h3_fits}{26}
extrapolations, so its isotherm decreased unless read from its monotone envelope (the running maximum of uptake over
pressure), as was done here. The estimated advantage of the hard characteristic curve over P was larger on the COFs
($R = \\V{cls_h1c_cof}{2.67}$) than on the MOFs (\\V{cls_h1c_mof}{0.69}); these are estimates without intervals at
\\V{n_cof}{8} and \\V{n_mof}{5} materials, and class is confounded with source paper. The overall comparison was
inconclusive ($R = \\V{h1c_R}{1.51}$, \\V{h1c_lo}{0.84} to \\V{h1c_hi}{2.87}). The characteristic curve is a common
temperature model for water in MOFs\\cite{liu2020}, and these results give no reason to prefer a van't Hoff mixture over
it for water in these frameworks. No curve was invariant within the precision of its data (spread of $A(q)$
\\V{aq_lo}{0.025} to \\V{aq_hi}{0.36}~kJ\\,mol$^{-1}$ across temperatures, ESI), yet over these short steps the
characteristic curves had the lowest median errors: approximate invariance was enough. \\W{n_two_train}{Eleven} of the
\\V{n_conf}{13} materials offer only two training temperatures in the extrapolation tasks; with two temperatures, fits
of nearly equal training loss disagreed by two orders of magnitude at a third temperature, as P's seeds did on
COF-SO\\ID{\\textsubscript{3}}H. The number of temperatures was not varied in this design, so its effect is an
interpretation, not a result; a test of it needs materials measured at many temperatures, such as Mg-SU-102. Until then,
learned isotherm models fitted to so few temperatures should report the spread over restarts, and water isotherms
measured at four or more temperatures, with deposited numbers, may matter more for temperature extrapolation than any
constraint tested here.

""")
block("S28 (one number per comparison for the F-none heat)", "On synthetic truths with exact heats, three of which lie", "the characteristic curve was far better",
"""On synthetic truths with exact heats, three of which lie
inside or next to P's function class, the unconstrained network failed the heat test in \\V{h2_fn_rec_fail}{28} of
\\V{h2_rec_per_cell}{130} tasks, and where both models returned a heat its error was \\V{h2b_fac_lo}{7} to
\\V{h2b_fac_hi}{42} times larger than P's (post hoc, failed tasks left out; with failed tasks ranked worst, as
pre-registered, the ratios are \\V{h2_fn_min}{0.007} to \\V{h2_fn_max}{0.056}, Fig.~\\ref{fig:heat}); """)
block("S29 S38? (six practices; reference-construction sentence moved to the Introduction)", "\\subsection{Recommendations for learned isotherm models}", "\\subsection{Limitations}",
"""\\subsection{Recommendations for learned isotherm models}

For anyone who builds or evaluates a learned isotherm model fitted to few temperatures, the study suggests six
practices:
\\begin{enumerate}
\\item Count shape violations on a grid finer than the points where any penalty is evaluated, and report the count:
a penalty weight chosen for accuracy left violations in a third of the fits (pre-registered), and a weight chosen on
tuning materials that showed no violations did not transfer to new ones (post hoc).
\\item Where a guarantee is wanted, build the property into the model; here no accuracy cost was detected, although
one of up to \\V{h1b_cost_pct}{65}\\% could not be excluded (pre-registered).
\\item Constrain the temperature dependence as well as the shape, at least the sign of the heats; the shape
constraints alone allowed P's worst failure (post hoc).
\\item Report the spread of the held-out error over restarts, which with two training temperatures can exceed two
orders of magnitude (descriptive; Table~S4).
\\item Compare with the characteristic curve, which had the lowest median error here (descriptive), and with a
classical isostere extrapolation, which could not be told apart from P (post hoc).
\\item Fix the comparison, its margin and the words of each outcome before the confirmatory fits, and check on
synthetic data whether each verdict can fail (Note~S\\snote{1}).
\\end{enumerate}

""")
block("M6 D4 B7 S30 S47 (Limitations: E in %, data scarcity, direction of the exclusion check, model scale)", "\\item \\emph{Sample and digitization.}", "\\item \\emph{Non-independence.}",
"""\\item \\emph{Sample and digitization.} The confirmatory set has \\V{n_conf}{13} materials, the number of MOFs and COFs with
water isotherms at three or more temperatures that passed our inclusion rules, and most of the isotherms were
digitized from published figures. Repeated isotherm measurements of one MOF are rare even for CO$_2$\\cite{park2017}, so
measurement scatter between laboratories could not be assessed here. The digitization error was measured
(Note~S\\snote{3}); it sets a floor of about \\V{e_floor_pct}{0.3}\\% of $\\qref$ on $E$, well below the smallest observed
errors (\\V{e_min_lo_pct}{0.8}\\% or more).
\\item \\emph{Exclusions.} Occlusion of markers excluded several data sets, and the excluded materials may differ from
the included ones; because occlusion happens where isotherms coincide in relative pressure, close to where the
characteristic curve holds, the exclusion may have removed materials favorable to A-hard, which remains a caveat on
that comparison. The pre-registered check found the excluded materials less, not more, invariant (median spread of
$A(q)$ \\V{aq_med_exc}{0.137} against \\V{aq_med_inc}{0.083}~kJ\\,mol$^{-1}$; ESI), but occlusion hides exactly the
points where curves coincide, so the check cannot rule the concern out. One data set was missed: MOF-801 was excluded
on the main-text figure of its study (seven points above zero humidity per temperature), but a supplementary figure of
the same study\\cite{kim2018} extends its isotherms at \\V{k18_lo}{15} to \\V{k18_hi}{65}~\\textdegree C to
\\V{k18_rh_lo}{80} to \\V{k18_rh_hi}{90}\\% relative humidity. It was found after the verdicts and was not digitized;
whether it would have passed the inclusion rules is open, because its points were not counted and the markers of two of
its temperatures largely overlap. The correction ledger records it.
""")
sub("S47 (model scale)", """\\item \\emph{Tuning.} The hyperparameters""", """\\item \\emph{Model scale.} Every model was fitted to one material at a time, with at most a few thousand parameters
(Table~S8); whether the results carry over to networks trained across many materials was not tested.
\\item \\emph{Tuning.} The hyperparameters""")
sub("S46 (the confound is inherent)", """\\item \\emph{The penalty comparator.} V-pen differs from P in two ways, the penalty and a relaxed
function class (capacities free in sign and every exponent free), so the H1b comparison cannot separate the two.""",
"""\\item \\emph{The penalty comparator.} V-pen differs from P in two ways, the penalty and a relaxed
function class (capacities free in sign and every exponent free), so the H1b comparison cannot separate the two; any
penalty comparator must relax the class (Methods).""")

# ------------------------------------------------------------------ Conclusions
sub("S9 (Conclusions item 1)", """violated in \\V{h3_vpen}{9} of \\V{h3_fits}{26} (pre-registered prediction met).""",
"""violated in \\V{h3_vpen}{9} of \\V{h3_fits}{26} (pre-registered).""")
sub("S40", """A far heavier penalty weight removed the violations only when it was found on the test materials;""",
"""A far heavier penalty weight removed the violations only when it was found on the confirmatory materials;""")
sub("S14 (Conclusions)", """The signs of the heats and expansion coefficients are the next thing to constrain""",
"""The signs of the heats and capacity temperature coefficients are the next thing to constrain""")
sub("S38 (a sentence for readers outside water sorbents)", """temperatures improve extrapolation was not tested here, and water isotherms measured at more temperatures are what
would test it.""", """temperatures improve extrapolation was not tested here, and water isotherms measured at more temperatures are what
would test it. Beyond water sorbents, the study shows how to test a constraint strategy so that a null result can be
told apart from an inconclusive one, and it suggests that when a model is fitted to few conditions, a guarantee by
construction is worth adopting for the guarantee alone.""")

# ------------------------------------------------------------------ Methods
sub("A8 (pre-registration reference)", """verdict were fixed in a pre-registration and frozen before any confirmatory fit.""",
"""verdict were fixed in a pre-registration\\cite{nosek2018} and frozen before any confirmatory fit.""")
block("S42 S34 (ledger sentence split; list moved to ESI Note S5)", "confirmatory scripts refuse to run if any of them differs. Every defect found", "\\subsection{Data curation}",
"""confirmatory scripts refuse to run if any of them differs. Every defect found in the design, code or data, before or
after the freeze, is listed with its cause and fix in a public ledger. It holds \\V{n_ledger_pre}{25} numbered entries
from before the freeze and \\V{n_ledger_post}{10} numbered analyses added after the verdicts (Note~S\\snote{5}). Dated
entries record data availability, data curation and checks of the text against the code; among them are a frozen file
changed after the freeze and then restored (no run read it), a freeze test that had failed since the freeze, the missed
MOF-801 data, and a deviation of the code from the frozen text in where the penalties' collocation points lie.

""")
sub("S43 (development data sources)", """and the development data from two further studies and
one of the same\\cite{rezk2012,cadiau2015,tan2021};""", """and the development data from two further
studies\\cite{rezk2012,cadiau2015} and from one of the confirmatory studies\\cite{tan2021};""")
block("S37 S39 (digitization: details to ESI Note S3; literature digitization theme cited)", "Isotherms published only as figures were digitized before any model was fitted.", "Only adsorption branches with",
"""Isotherms published only as figures were digitized before any model was fitted, a route to literature adsorption data
that is now also being standardized\\cite{aif2026}. Vector figures were read from the PDF drawing commands and raster
figures by template matching with the figure's own marker footprint; no physical prior was used to filter points. The
method was validated against published numeric data before any fit: on Mg-SU-102 the vector extraction recovered
\\V{dig_vec_n}{198} of \\V{dig_vec_truth}{198} points, and on raster figures from another study\\cite{kang2024} the
root-mean-square uptake error was \\V{dig_ras_lo}{0.11} to \\V{dig_ras_hi}{0.19}\\% of the axis span, with no false
detections (Note~S\\snote{3}).

""")
sub("A5 (approximations of the ideal-gas Clausius-Clapeyron heat)", """This is the ideal-gas form of the Clausius--Clapeyron relation; in the same approximation the""",
"""This is the ideal-gas form of the Clausius--Clapeyron relation, which neglects gas non-ideality and the volume of the
adsorbed phase\\cite{pan1998}; in the same approximation the""")
sub("S14 (alpha_k named and defined)", """with $c_{k0} > \\C{0}$; the expansion coefficient
$\\alpha_k$ is the relative rate at which a term's capacity falls as the temperature rises.""",
"""with $c_{k0} > \\C{0}$; the capacity temperature coefficient
$\\alpha_k$ (called an expansion coefficient by analogy with Dubinin's thermal-expansion term) is the relative rate at
which a term's capacity falls as the temperature rises.""")
sub("S14", """The capacities and the
exponents are constrained; the heats $Q_k$ and the expansion coefficients $\\alpha_k$ are not, in sign or size.""",
"""The capacities and the
exponents are constrained; the heats $Q_k$ and the coefficients $\\alpha_k$ are not, in sign or size.""")
sub("S46 (any penalty comparator relaxes the class)", """with the same initial function and the same tuned structure.""",
"""with the same initial function and the same tuned structure. Any penalty comparator must relax the function class,
because a monotonicity penalty is identically zero on the constrained class; the comparison of P with V-pen therefore
compares two routes to the same admissible set, a constraint built into the class and a relaxed class with a penalty,
and cannot separate the penalty from the relaxation (Limitations).""")
sub("S32 (H3 domain defined as the pre-registration does)", """inside the pre-registered H3 domain, the part of $G$ within \\V{col_dt}{15}~K of
all measured temperatures and up to \\V{col_top}{0.9}~$p_{\\mathrm{sat}}$;""",
"""inside the pre-registered H3 domain, the part of $G$ from \\V{col_dt}{15}~K below the lowest to \\V{col_dt}{15}~K
above the highest measured temperature and up to \\V{col_top}{0.9}~$p_{\\mathrm{sat}}$;""")
sub("S20 (truth-family abbreviations defined)", """The \\W{n_truth_word}{five} truth families are a Langmuir site plus a cooperative Sips site with a heat capacity, a
Dubinin--Astakhov curve, a Fowler--Guggenheim isotherm with lateral attraction, strong hydrophilic sites with a heat
that falls steeply with loading, and a Sips isotherm whose capacity falls with temperature
(Note~S\\snote{2}).""",
"""The \\W{n_truth_word}{five} truth families are a Langmuir site plus a cooperative Sips site with a heat capacity (KS), a
Dubinin--Astakhov curve (DA), a Fowler--Guggenheim isotherm with lateral attraction (FG), strong hydrophilic sites with
a heat that falls steeply with loading (HS), and a Sips isotherm whose capacity falls with temperature (TC;
Note~S\\snote{2}).""")
sub("A4 (calorimetric-source sentence restricted to the data set)", """For MOFs with multi-temperature isotherms our search found one verified
calorimetric source,""", """For the MOFs in our data set our search found one verified
calorimetric source,""")
sub("A4", """\\V{k16_T2}{100}~\\textdegree C\\cite{kim2016}; for COFs it found none.""",
"""\\V{k16_T2}{100}~\\textdegree C\\cite{kim2016}; for COFs it found none. Outside the data set, simultaneous calorimetric
and uptake measurements of water on MIL-101(Cr) found one of the tested isotherm equations consistent with
both\\cite{khan2025}.""")
sub("S33 (verdict words of H3 as fixed in advance)", """The words follow a table fixed in advance: at least \\V{h3_thr_pct}{20}\\% of fits when the lower bound
reaches \\V{h3_thr_pct}{20}\\%, no violations detected when no fit violates, fewer than \\V{h3_thr_pct}{20}\\% when
the upper bound is below it, and an uncertain rate otherwise.""",
"""The words follow a table fixed in advance, abbreviated in Table~S3: `often', violates in at least
\\V{h3_thr_pct}{20}\\% of fits (lower Wilson bound at least \\V{h3_thr_pct}{20}\\%); `none', no violations detected;
fewer than \\V{h3_thr_pct}{20}\\% when the upper bound is below it; and `some', violates in some fits, whether the rate
reaches \\V{h3_thr_pct}{20}\\% being uncertain.""")
sub("S49 (how the model heat was averaged)", """and each model's $\\Qst$ was averaged at \\V{mof_T}{30}~\\textdegree C over the
loadings of the calorimetric measurement, for comparison with its integral value.""",
"""and each model's $\\Qst$ at \\V{mof_T}{30}~\\textdegree C was averaged over the states of a pressure grid uniform in
$\\ln p$ whose model uptake lies in the narrow loading window of the calorimetric measurement (an arithmetic mean over
states, not a loading-weighted integral), for comparison with its integral value.""")
block("S34 (Analyses added after the verdicts: list moved to ESI Note S5)", "The following were specified only after the confirmatory verdicts were known and are listed in the correction",
"The pre-registration requires the seed spread of the held-out error to be reported",
"""Ten analyses were specified only after the confirmatory verdicts were known (ledger X-1 to X-10, Note~S\\snote{5}); each
is labelled post hoc where it is reported.
""")
sub("S24 (step definition kept; first sentence moved to ESI)", """The step position of a curve at the held-out
temperature is the $\\pss$ at which it first reaches half of its own uptake at $\\pss = \\V{rule2_cut}{0.90}$.""",
"""The step position of a curve at the held-out
temperature is the $\\pss$ at which it first reaches half of its own uptake at $\\pss = \\V{rule2_cut}{0.90}$ (results in
Note~S\\snote{6}).""")
block("D5 M7 (Use of generative AI, Methods: tools, models, how prompted, two examples, figures)", "\\paragraph*{Use of generative AI.}", "\\subsection{Statistics}",
"""\\paragraph*{Use of generative AI.} The first author used two generative AI tools from Anthropic in this work: Claude
Code, with the models Claude Opus~\\ID{5} and Claude Opus~\\ID{5.5}, and Claude Science, with the model Claude
Opus~\\ID{5.5}. They were used to write, run and check the code of the analysis and the figures (including the second
scorer described under Pre-registration), to draft and edit the text, to check bibliographic records, and to review the
pre-registration, the code and the manuscript. The prompts were plain-language task instructions from the first author
and, where one agent handed a task to another, written task briefs, with the files of the repository as working
context. Two examples are a brief to write a second scorer from the frozen pre-registration text alone, without
importing the analysis code, and a brief to audit the reference list against the bibliographic records. Code and text
produced with the tools were committed to the public repository, where the test suite, the freeze-manifest check and
the manuscript build that checks every number against its source file apply to them. No generative image model was
used: every figure was drawn by the plotting scripts of the repository from its result files. The session records can
be provided to the editor on request. The Acknowledgements give the tool details.

""")
block("S35 A6 A7 (statistics wording; method references)", "The unit is the material ($n = \\V{n_conf}{13}$).", "The one declared primary claim,",
"""The unit is the material ($n = \\V{n_conf}{13}$). For each comparison of P with a model X,
$d_m = e_m(\\mathrm{P}) - e_m(\\mathrm{X})$ was tested with the exact two-sided Wilcoxon signed-rank test, the test
recommended for comparing two methods over several data sets\\cite{demsar2006}, with Holm correction\\cite{holm1979} over
the \\W{n_holm_word}{four} confirmatory comparisons (penalty model, characteristic curve, generic network, dual-site
Sips). The effect is the Hodges--Lehmann estimate\\cite{hodges1963} with exact \\V{ci_main}{95}\\% and \\V{ci_aux}{90}\\%
intervals from the signed-rank distribution, reported as the error ratio $R = \\C{10}^{d}$; these intervals need no
parametric form but assume that $d_m$ is symmetric about its median, so percentile bootstrap intervals, which do not,
are given in Table~S7. A failed fit was ranked worst, never dropped. The words of each verdict follow a table fixed in
advance (Table~\\ref{tab:verdicts}), with a smallest effect of interest of \\V{sesoi_pct}{25}\\%
($R = \\V{sesoi_lo}{0.8}$ or $\\V{sesoi_hi}{1.25}$), fixed in advance as equivalence testing requires\\cite{lakens2017} and
in line with protocols for practically significant method comparisons in molecular machine learning\\cite{ash2025}. """)

# ------------------------------------------------------------------ end matter
block("D6 M8 (Data availability: both DOIs, representative open dataset, reviewer access, run time)", "\\section*{Data availability}", "\\section*{Acknowledgements}",
"""\\section*{Data availability}

The pre-registration, the freeze manifest with the SHA-256 of every frozen file, the correction ledger, the
digitization provenance of every source (axis calibration, quality gates and point counts), all run records and all
results are public at \\url{https://github.com/abdulhamidbatayhi123/ai-isotherm-thermo} (tag v\\ID{1.1.7}, commit
\\ID{c5ce7e2}) and archived on Zenodo: version~\\ID{1.1.7}, used for every result in this article, DOI:
\\ID{10.5281/zenodo.24448979}\\cite{zenodo_p3a}; all versions, including
the latest, DOI: \\ID{10.5281/zenodo.24120764}. All code (Python, MIT
license) is in the same repository and archive, with the exact versions of the fitting packages in
requirements-lock.txt, the tuned configuration and parameter count of every model in machine-readable files
(results/dev\\_best\\_configs.json, results/model\\_configs\\_params.json), and a manuscript build
(paper/tex/build\\_ms.py and make\\_tables.py) that regenerates every table and checks every number in the text against
its source file from the archived run records, without refitting; a full confirmatory rerun takes about
\\V{fit_h}{26.4}~h of recorded fit time (median \\V{fit_med_s}{143}~s per run record).

\\emph{Representative open dataset.} The isotherm data are third-party data, and their availability follows the
license of each source (data/open/README.md). The point lists of the \\W{open_conf_word}{six} confirmatory materials and
the \\W{open_dev_word}{one} development material whose sources are published under CC BY~\\ID{4.0} are in the repository
and archive (data/open, \\V{open_pts}{496} points, copied unchanged from the data set used, with attribution).

\\emph{Restricted data.} For \\W{free_conf_word}{six} further confirmatory and \\W{free_dev_word}{three} development
materials the repository's scripts extract the points from freely available sources: records of the NIST/ARPA-E
adsorption database\\cite{isodb} (NIST Standard Reference Data, not licensed for redistribution), a source-data file under
CC BY-NC-ND~\\ID{4.0}, and open-access supporting information under CC BY-NC-ND~\\ID{4.0} or the ACS AuthorChoice terms.
The points of the remaining material, COF-432, come from a subscription article and are regenerated by the same scripts
from it. The SHA-256 of the full data set used is in the freeze manifest, so a regenerated set can be checked against it
exactly. For peer review, the complete point lists, including those that cannot be redistributed, are provided to the
editor, referees and data reviewer as a confidential file uploaded with the submission.

""")
block("D5 M7 (Acknowledgements: tools, models, uses, responsibility)", "\\emph{Use of generative AI tools.}", "{\\raggedright",
"""\\emph{Use of generative AI tools.} During this work the first author used Claude Code (Anthropic; models Claude
Opus~\\ID{5} and Claude Opus~\\ID{5.5}) and Claude Science (Anthropic; model Claude Opus~\\ID{5.5}) as tools (i) to draft and
language-edit the manuscript, the ESI and the cover letter (all sections); (ii) to write, run and check the code of the
analysis and the figures, including the second scorer used to cross-check the analysis; (iii) to check bibliographic
records; and (iv) to review the pre-registration, the code and the manuscript before submission (the analyses added at
these internal reviews are X-7 to X-10, Note~S\\snote{5}). No generative image model was used. The first author designed
the study, directed all work, made or approved every scientific decision, and reviewed, verified and edited all content
produced with these tools; the numbers in the text are checked against their source files by the repository's
manuscript build. The AI tools are not authors; both authors take full responsibility for the content of the article.

""")
sub("refs file", "\\input{refs_main_rsc.tex}", "\\input{refs_main_v2.tex}")

# ------------------------------------------------------------------ ESI
sub("D1 T17 T22 (ESI title)", "Electronic Supplementary Information (ESI) for: " + OLD_TITLE, "Electronic Supplementary Information (ESI) for: " + TITLE, ESI)
sub("S34 S39 (contents)", """Contents: Tables S1--S9; Fig.~S1; Notes S1--S4 (synthetic worlds and power; synthetic truths for the
isosteric heat; digitization error; model definitions); references.""", """Contents: Tables S1--S9; Fig.~S1; Notes S1--S6 (synthetic worlds and power; synthetic truths for the
isosteric heat; digitization; model definitions; analyses added after the verdicts; further descriptive and post hoc
results); references.""", ESI)
sub("S32 M4 S33 S44 (Table S3 caption)", """inside the H3 domain (within
\\V{col_dt}{15}~K of all measured temperatures and up to \\V{col_top}{0.9}~$p_{\\mathrm{sat}}$; the penalties acted""",
"""inside the H3 domain (from
\\V{col_dt}{15}~K below the lowest to \\V{col_dt}{15}~K above the highest measured temperature and up to
\\V{col_top}{0.9}~$p_{\\mathrm{sat}}$; the penalties acted""", ESI)
sub("S33 S44 M4", """Class, the pre-registered word. Isosteric heat (pre-registered strict counts, reported
after ledger X-5): fits""", """Class, the pre-registered word (often, some, none; Methods, Admissibility). Isosteric heat (pre-registered strict
counts): fits""", ESI)
sub("M4", """of the reported seeds (ledger X-4; computed for the models in the H1 comparisons and V-none, -- otherwise).}""",
"""of the reported seeds (ledger X-4; computed for the models in the H1 comparisons and V-none, -- otherwise). A fit can
count in both the $<\\C{0}$ and the $>\\V{qst_hi}{150}$ column.}""", ESI)
sub("T15 (hyphenation)", """In FW the comparison of P with the free temperature network F-hard still read""",
"""In FW the comparison of P with the free-temperature network F-hard still read""", ESI)
sub("S44 (what was counted)", """In FLAT the unconstrained network F-none violated
physics ``often''.""", """In FLAT the unconstrained network F-none violated the shape
conditions in at least \\V{h3_thr_pct}{20}\\% of fits (``often'').""", ESI)
sub("S39 (digitization method details moved here from Methods)", """\\section*{Note~S\\snote{3}: Digitization error}

""", """\\section*{Note~S\\snote{3}: Digitization error}

Vector figures were read from the PDF drawing commands, with marker centers mapped through the axis ticks; raster
figures by template matching with the figure's own marker footprint, with tick marks located to sub-pixel precision and
an open-marker veto against desorption points. No physical prior was used to filter points.
""", ESI)
sub("S14 (ESI naming)", """The heats $Q_k$ and the
expansion coefficients $\\alpha_k$ are unconstrained in sign.""", """The heats $Q_k$ and the
capacity temperature coefficients $\\alpha_k$ are unconstrained in sign.""", ESI)
sub("S14", """seeded jitter of standard deviation \\V{q_jit}{5}~kJ\\,mol$^{-1}$, the expansion coefficients at zero,""",
"""seeded jitter of standard deviation \\V{q_jit}{5}~kJ\\,mol$^{-1}$, the capacity temperature coefficients at zero,""", ESI)
sub("S34 S39 (new Notes S5 and S6)", "\\input{refs_esi_rsc.tex}", r"""\section*{Note~S\snote{5}: Analyses added after the verdicts}

The following were specified only after the confirmatory verdicts were known and are listed in the correction ledger
(the main text labels each as post hoc where it is reported):
\begin{itemize}
\item X-1: the form of the seed-spread report and two exploratory checks of the primary comparison;
\item X-2: the code of the declared interpolation comparisons and of the step-position error;
\item X-3: a wrapper that feeds the frozen sensitivity script the sharded run files;
\item X-4: refits of the reported seeds to split the heat-range count by sign and domain, record P's fitted heats
and save the predicted isotherms, the class split of every comparison, a same-source check and the heat comparison
without imputed failures;
\item X-5: the reporting of the pre-registered heat-range count;
\item X-6: an exploratory variant of P with positive heats and non-negative capacity temperature coefficients, P-sign,
designed after a failure seen in X-4 and defined in Note~S\snote{4};
\item X-7: the refit of V-pen with the monotonicity penalty on its own, heavier weight, the heat-range count
restricted to the H3 domain and the distance of each extrapolation from the nearest training temperature,
added at an internal review;
\item X-8: the choice of that weight on the development materials by a rule written in the ledger before those
fits, a classical isostere extrapolation (Note~S\snote{4}), the heat at the held-out temperature inside the window of
the synthetic heat test, and the summary of every model in the main text's model table, added at a further internal
review;
\item X-9: exact refits of the reported seeds of V-pen, F-pen and A-pen, of V-none and F-none, and of P
(\V{x9_n}{156} fits), to locate each violation inside or beyond the range where the penalties acted, and the loadings
at which P's heats left the range, added at a pre-submission review;
\item X-10: the heat range of the exact synthetic truths of van't Hoff type on the evaluation grid, added at the
same review.
\end{itemize}

\section*{Note~S\snote{6}: Further descriptive and post hoc results}

\paragraph{Where the heats leave the range (post hoc, X-9 and X-10).} The exact heat of the capacity-loss truth of
the synthetic heat test, a Sips isotherm whose capacity falls by \V{tc_rate}{0.2}\% per kelvin, exceeded
\V{qst_hi}{150}~kJ\,mol$^{-1}$ on the grid for \V{x10_tc_n}{8} of the \V{n_conf}{13} materials (\V{x10_tc_in}{8} of them
inside the H3 domain), always at loadings of at least \V{x10_tc_qrel}{0.73}~$\qref$ and on up to \V{x10_tc_frac}{13}\% of
the grid points, while the two other truths of van't Hoff type (KS and HS), which have no capacity loss, stayed in range
for every material (\W{x10_ks_hs}{zero} exceedances; the Dubinin--Astakhov and Fowler--Guggenheim truths were not
evaluated). In \W{x9_p_hi_sat}{four} of P's \W{x9_p_hi_n}{six} fits with heats above \V{qst_hi}{150}~kJ\,mol$^{-1}$,
those heats occurred only above \V{x9_p_hi_satq}{0.81}~$\qref$; in the other \W{x9_p_hi_low_n}{two} they began at
\V{x9_p_hi_low_a}{0.055} and \V{x9_p_hi_low_b}{0.085}~$\qref$. In P's fits with out-of-range heats, a median of
\V{p_frac_pct}{24}\% of the grid points were out of range, including points near saturation.

\paragraph{Heat at the held-out temperature (post hoc, X-8).} Inside the loading window of the synthetic heat test
(\V{h2_win_lo}{0.1} to \V{h2_win_hi}{0.9}~$\qref$), P's heat left the range \V{qst_lo}{0} to
\V{qst_hi}{150}~kJ\,mol$^{-1}$ in \V{hw_p}{5} of \V{h3_fits}{26} extrapolations (\V{hw_p_neg}{3} negative,
\V{hw_p_high}{2} above \V{qst_hi}{150}~kJ\,mol$^{-1}$); V-pen's heat was out of range or undefined in \V{hw_vp}{5}
(\V{hw_vp_und}{3} undefined), P-sign's out of range in \V{hw_ps}{3}, and A-hard's and C1's in none.

\paragraph{MOF-801 data (descriptive check).} The isotherms of the calorimetric check were digitized from the main-text
figure of their study\cite{kim2018}, which stops at \V{k18_fig_rh}{40}\% relative humidity and gives seven points
above zero humidity per temperature, fewer than the inclusion rule requires; V-pen had only \V{mof_vp_states}{9} states
in the loading window. A supplementary figure of that study, not examined before the freeze, extends four of the
isotherms further (main text, Limitations).

\paragraph{Position of the uptake step (descriptive).} For water in these frameworks, the position of the uptake step
is the main feature that moves with temperature. This analysis was declared in advance, but its script and the
reading of its definition date from after the verdicts. We refitted the reported seed of every extrapolation fit of
the \W{n_step_cells}{six} models in the H1 comparisons (\V{step_n}{156} fits, each reproducing its recorded error
exactly); the median absolute error in the relative pressure of the step at the held-out temperature was
\V{step_vp}{0.011} for V-pen, \V{step_c1}{0.013} for C1, \V{step_ah}{0.014} for A-hard and \V{step_p}{0.014} for P,
against \V{step_fn}{0.028} for F-none and \V{step_fh}{0.059} for F-hard.

\input{refs_esi_v2.tex}""", ESI)

# ------------------------------------------------------------------ layout constants marked as non-data for the number gate
suball("gate: layout constants wrapped in \\C{}", "\\hspace*{-1.8em}", "\\hspace*{-\\C{1.8}em}", 3)
suball("gate: layout constants wrapped in \\C{}", "{\\linewidth}{0.4pt}", "{\\linewidth}{\\C{0.4}pt}", 2)
sub("gate: layout constants wrapped in \\C{}", "\\setstretch{1.15}", "\\setstretch{\\C{1.15}}")

# ------------------------------------------------------------------ S39 length: repetition removed, detail to the ESI (applied last)
block("S39 S27 (Discussion: sign of the heat, without repetition; P-sign ratios to Note S6)", "\\subsection{Temperature dependence and the sign of the heat}", "\\subsection{Interpreting the inconclusive accuracy comparison}",
"""\\subsection{Temperature dependence and the sign of the heat}

The shape constraints say nothing about how the isotherm moves with temperature. P's heats $Q_k$ and capacity
temperature coefficients $\\alpha_k$ were free in sign: in \\V{h3q_p_nega}{24} of its \\V{h3_fits}{26} extrapolation fits
P used at least one term whose capacity rises with temperature, and its heat was negative somewhere on the grid in
\\V{h3q_p_neg}{10}. On COF-SO\\ID{\\textsubscript{3}}H, P's five seeds fitted the two training temperatures almost equally
well (training losses within \\V{so3h_loss_spread}{9}\\%), and the selection rule picked one with a negative heat and a
capacity rising with temperature. V-pen, V-none and C1 have the same sign freedom; on that fit their reported seeds
happened to extrapolate well (V-pen, $E = \\V{vp_so3h_pct}{3.4}\\%$). For water in rigid frameworks, whose adsorption is
exothermic, $Q_k > \\C{0}$ and $\\alpha_k \\ge \\C{0}$ are natural constraints that P lacks; with both, every term's
affinity and capacity fall with temperature, so the heat is positive by construction. A recent sorption model makes the
opposite choice, keeping its thermodynamic constraints as penalties and bringing the temperature dependence in through
input features\\cite{nooraiepour2026}; here, the free sign gave the worst extrapolation. In an exploratory refit with
the two sign constraints added and nothing else changed (P-sign; same initial function per seed; post hoc, Methods),
the COF-SO\\ID{\\textsubscript{3}}H extrapolation fell from $E = \\V{sulfo_sel_pct}{404}\\%$ to \\V{ps_so3h_pct}{5.6}\\%, with
all five seeds between \\V{ps_so3h_lo_pct}{5.6}\\% and \\V{ps_so3h_hi_pct}{17}\\%. P-sign was not better everywhere: on
COF-482-hydrazide in E-high its error was \\V{ps_482_pct}{60}\\% against \\V{p_482_pct}{9.3}\\% for P, \\V{ps_high}{8} of
its \\V{ps_fits}{26} extrapolations still had heats above \\V{qst_hi}{150}~kJ\\,mol$^{-1}$ somewhere on the grid (where on
the grid was not analyzed), and over all materials its error relative to P was \\V{ps_vs_p}{0.81} (\\V{ps_vs_p_lo}{0.54}
to \\V{ps_vs_p_hi}{1.05}; comparisons with the other models in Note~S\\snote{6}). Most of its capacity temperature
coefficients sat at the bound zero (\\V{ps_alpha0}{131} of \\V{ps_alpha_n}{156}), so the variant behaved mostly as P with
positive heats and capacities independent of temperature. It was designed after the confirmatory results were known,
from one failure, and is a hypothesis for a future pre-registered test, not a result of this one.

""")
block("S39 S5 (inconclusive comparison: repetition removed)", "\\subsection{Interpreting the inconclusive accuracy comparison}", "\\subsection{Temperature structure and the number of temperatures}",
"""\\subsection{Interpreting the inconclusive accuracy comparison}

The pre-registered primary claim, non-inferiority of P within the \\V{sesoi_pct}{25}\\% margin, was not supported: the
upper bound of the error ratio against V-pen, \\V{h1b_hi}{1.65}, exceeded \\V{sesoi_hi}{1.25}, so a cost above
\\V{sesoi_pct}{25}\\% is not excluded. Nor do the data indicate such a cost: $R = \\V{h1b_R}{1.10}$, and P was more
accurate on \\V{h1b_nneg}{6} of the \\V{n_conf}{13} materials. Even at the planned spread, the criterion would have been
met under equal accuracy with a probability of only \\V{ni_power_n}{0.51} to \\V{ni_power_t}{0.74} (normal or
heavy-tailed differences), which is why the pre-registration made the estimates with their intervals the primary result
and the verdict words a secondary layer. The observed spread of the per-material differences, \\V{h1b_sd_obs}{0.30}
decades, comes almost entirely from COF-SO\\ID{\\textsubscript{3}}H (without it, \\V{h1b_sd_wo}{0.13} decades, below the
planned \\V{h1b_sigma}{0.158}); without that material the bound, over \\W{n_conf_less1}{twelve} materials, stays above
the margin ($R = \\V{xl_h1b_R}{1.05}$, up to \\V{xl_h1b_hi}{1.35}), and with each error replaced by its median over the
seeds it is \\V{xm_h1b_hi}{1.24} (post hoc). We report the pre-registered verdict and do not claim non-inferiority. The
pre-registered prediction that P would extrapolate better than the generic network F-none (H1d) was not confirmed
either ($R = \\V{h1d_R}{0.63}$, \\V{h1d_lo}{0.40} to \\V{h1d_hi}{1.22}).

""")
block("S39 S31 S41 T20 (temperature structure: repetition removed)", "\\subsection{Temperature structure and the number of temperatures}", "\\subsection{Isosteric heat}",
"""\\subsection{Temperature structure and the number of temperatures}

The descriptive contrasts suggest, without testing it, that the temperature structure limits extrapolation more than
the shape constraints do (Table~\\ref{tab:cells}). Within the free-temperature column the hard shape constraints did not
help: F-hard had the largest median error of any model, \\V{cs_fhard}{19.6}\\%, against \\V{cs_fpen}{7.1}\\% for the
penalized network F-pen and \\V{medE_fnone}{10.8}\\% for F-none, and the free networks had the largest seed spread; that
P was more accurate than F-hard on \\V{h1a_nneg}{11} of \\V{n_conf}{13} materials says little, because this comparison
cannot fail with two training temperatures. The characteristic curves had the lowest median errors, and the isostere
extrapolation, a classical baseline with no fitted model, could not be told apart from P ($R = \\V{iso_R}{1.10}$,
\\V{iso_lo}{0.70} to \\V{iso_hi}{1.84}; post hoc), although its isosteres crossed by more than the counting tolerance in
\\V{iso_fold}{15} of \\V{h3_fits}{26} extrapolations, so its isotherm decreased unless read from its monotone envelope
(the running maximum of uptake over pressure), as was done here. No characteristic curve was invariant within the
precision of its data (spread of $A(q)$ \\V{aq_lo}{0.025} to \\V{aq_hi}{0.36}~kJ\\,mol$^{-1}$ across temperatures, ESI),
yet over these short steps the characteristic curves had the lowest median errors: approximate invariance was enough.
The characteristic curve is a common temperature model for water in MOFs\\cite{liu2020}, and these results give no
reason to prefer a van't Hoff mixture over it for water in these frameworks. \\W{n_two_train}{Eleven} of the
\\V{n_conf}{13} materials offer only two training temperatures in the extrapolation tasks; with two temperatures, fits
of nearly equal training loss disagreed by two orders of magnitude at a third temperature, as P's seeds did on
COF-SO\\ID{\\textsubscript{3}}H. The number of temperatures was not varied in this design, so its effect is an
interpretation, not a result; a test of it needs materials measured at many temperatures, such as Mg-SU-102. Until
then, learned isotherm models fitted to so few temperatures should report the spread over restarts, and water isotherms
measured at four or more temperatures, with deposited numbers, may matter more for temperature extrapolation than any
constraint tested here.

""")
block("S39 S28 (isosteric heat: repetition removed)", "\\subsection{Isosteric heat}", "\\subsection{Recommendations for learned isotherm models}",
"""\\subsection{Isosteric heat}

A model's isosteric heat is a temperature derivative of its isotherm, so it inherits the weaknesses of the temperature
structure. On the synthetic truths, the unconstrained network failed \\V{h2_fn_rec_fail}{28} of \\V{h2_rec_per_cell}{130}
heat tasks, and where both models returned a heat its error was \\V{h2b_fac_lo}{7} to \\V{h2b_fac_hi}{42} times larger
than P's (post hoc, failed tasks left out; with failed tasks ranked worst, as pre-registered, the ratios are
\\V{h2_fn_min}{0.007} to \\V{h2_fn_max}{0.056}); the characteristic curve was far better on its own family and
\\V{h2_ah_fac_lo}{2.4} to \\V{h2_ah_fac_hi}{43} times worse elsewhere, because it fixes the heat to the vaporization
enthalpy plus the adsorption potential. P and the penalty model gave heats of similar quality, and P's median heat error
per family was \\V{h2_p_fam_lo}{0.09} to \\V{h2_p_fam_hi}{1.45}~kJ\\,mol$^{-1}$, including the two families outside its
function class. The five truths, however, all have positive heats and no capacity that rises with temperature, so the
synthetic test could not expose the sign freedom behind P's out-of-range heats on the real data, and no calorimetric
heat exists for the confirmatory materials.

""")
block("S39 (data set variants: detail to Note S6)", "\\subsubsection*{Sensitivity to the data set}", "\\subsubsection*{Comparison with a calorimetric heat}",
"""\\subsubsection*{Sensitivity to the data set}

On the \\W{sv_n}{seven} pre-registered data set variants (Table~S6), the ratio against V-pen stayed between
\\V{sv_h1b_rlo}{0.97} and \\V{sv_h1b_rhi}{1.19}, its verdict was inconclusive in \\W{sv_h1b_inc}{five} variants and
equivalent in \\W{sv_h1b_eq}{two}, and the non-inferiority bound fell below \\V{sesoi_hi}{1.25} in \\W{sv_ni_met}{one}
(details in Note~S\\snote{6}).

""")
block("S39 (seed-spread report and step-position method to Note S5)", "Ten analyses were specified only after the confirmatory verdicts were known", "\\subsection{Software}",
"""Ten analyses were specified only after the confirmatory verdicts were known (ledger X-1 to X-10, Note~S\\snote{5}); each
is labelled post hoc where it is reported, and Note~S\\snote{5} also gives the form of the seed-spread report and the
method of the step-position error.

""")
sub("S39 (Tasks and outcomes: deviation stated once)", """The pre-registered text placed the collocation points of the penalties in the same
domain, but the frozen code placed them within \\V{col_dt}{15}~K of the training temperatures (Models), so on the
held-out side the H3 domain extends past the penalized range by the distance of the held-out temperature from the
nearest training temperature. The ledger records this deviation from the pre-registration, and a post hoc analysis
(X-9 below) locates the violations.""", """The pre-registered text placed the collocation points of the penalties in the
same domain, but the frozen code placed them within \\V{col_dt}{15}~K of the training temperatures (Models); the ledger
records this deviation, and a post hoc analysis (X-9) locates the violations (Results).""")
sub("S39 (Introduction para 2 condensed)", """ For Mg-SU-102, the authors measured
isotherms from \\V{c33_lo}{15} to \\V{c33_hi}{55}~\\textdegree C but judged only those from \\V{c33_heat_lo}{25} to
\\V{c33_heat_hi}{40}~\\textdegree C to have enough data points for reliable heat fits\\cite{oppenheim2025}.""", "")
sub("S39 (Introduction para 2 condensed)", """ Statistical thermodynamics gives a characteristic curve when added
sorbate contributes purely energetically, and a temperature-dependent isotherm when sorbate number correlates with
entropy\\cite{shimizu2021}.""", "")
sub("S39 (Introduction para 3 condensed)", """ A graph transformer extrapolates MOF isotherms in pressure, not
temperature, from a few points\\cite{chen2022jcim}.""", "")

sub("S39 (moved here: P-sign against the other models; data set variants; seed-spread report and step method)", "\\paragraph{MOF-801 data (descriptive check).}",
r"""\paragraph{P-sign against the other models (exploratory, X-6).} P-sign's error relative to V-pen was
\V{ps_vs_vp}{0.96} (\V{ps_vs_vp_lo}{0.77} to \V{ps_vs_vp_hi}{1.16}), to C1 \V{ps_vs_c1}{0.98} (\V{ps_vs_c1_lo}{0.81} to
\V{ps_vs_c1_hi}{1.09}) and to A-hard \V{ps_vs_ah}{1.16} (\V{ps_vs_ah_lo}{0.70} to \V{ps_vs_ah_hi}{1.99}); its
\V{ps_alpha_n}{156} capacity temperature coefficients come from \V{ps_fits_all}{39} fits over all three tasks.

\paragraph{Data set variants (pre-registered sensitivity analyses).} Without the coverage rule, which admits
\V{sv_none_n}{23} materials including isotherms with occluded markers, the ratio against V-pen was
$R = \V{sv_none_h1b}{1.05}$ (\V{sv_none_h1b_lo}{0.97} to \V{sv_none_h1b_hi}{1.20}), the one variant in which the
non-inferiority bound fell below the margin (equivalence uses the \V{ci_aux}{90}\% interval and non-inferiority the
upper \V{ci_main}{95}\% bound, so a variant can be equivalent without meeting non-inferiority). In the same variant P
extrapolated better than F-none ($R = \V{sv_none_h1d}{0.59}$, Holm-adjusted $p = \V{sv_none_h1d_p}{0.012}$), and the
comparison with the characteristic curve remained inconclusive after the Holm correction ($R = \V{sv_none_h1c}{1.52}$,
unadjusted interval \V{sv_none_h1c_lo}{1.06} to \V{sv_none_h1c_hi}{2.19}, which excludes one; Holm-adjusted
$p = \V{sv_none_h1c_p}{0.064}$). Shifting every digitized isotherm by the largest measured systematic digitization error
changed no verdict except that against F-none in one of the two perturbed copies, where it read ``P extrapolates
better'' (Table~S6).

\paragraph{MOF-801 data (descriptive check).}""", ESI)
sub("S39 (seed-spread report and step method, moved from Methods)", "\\section*{Note~S\\snote{6}: Further descriptive and post hoc results}",
r"""The pre-registration requires the seed spread of the held-out error to be reported without fixing its form; we
report, per model, the median over its extrapolation fits of the range of $\log_{10}E$ over the \V{n_seeds}{5} seeds,
and how often the seed with the lowest training loss had the best or the worst held-out error. Two exploratory checks
of the primary comparison followed from it: every fit's error replaced by its median over the seeds, for every model,
which uses no held-out information to choose among seeds; and the material with the largest paired difference left
out. Both reuse the frozen analysis code. The step-position error, declared in advance but without a frozen script,
needs the fitted curves, which the run records do not keep: the selected seed of each extrapolation fit of the
\W{n_step_cells}{six} models in the H1 comparisons (P, its four confirmatory comparators and the descriptive F-hard) was
refitted with the frozen code and configuration, and the refit had to reproduce the recorded error. The step position
of a curve at the held-out temperature is the $\pss$ at which it first reaches half of its own uptake at
$\pss = \V{rule2_cut}{0.90}$.

\section*{Note~S\snote{6}: Further descriptive and post hoc results}""", ESI)

block("S39 S1 (contributions condensed; details stay in Results and Methods)", "The study makes four contributions.", "P serves as the reference construction for this comparison",
"""The study makes four contributions.
\\begin{enumerate}
\\item A benchmark protocol for constraint strategies in learned models of scientific data: a pre-registered factorial
design; synthetic worlds (simulated data sets with known truths) that checked, before the confirmatory fits, whether
each verdict could fail, with the result reported where it could not; the power at the margin; scoring by the frozen
analysis code and by a second scorer written separately from the frozen text; and a public record of every deviation.
\\item A pre-registered admissibility result: the hard constraints exclude shape violations by construction, whereas
the penalty left them in \\V{h3_vpen}{9} of \\V{h3_fits}{26} extrapolations at its accuracy-tuned weight. In post hoc
refits, a monotonicity weight $\\C{10}^{\\V{vw_e3}{6}}$ times heavier removed them, but that weight was found by looking at
the confirmatory materials; the weight a rule chose on the development materials left \\V{vw_sel_in}{4}.
\\item A pre-registered, inconclusive accuracy comparison of the hard constraints with the penalty (error ratio
\\V{h1b_R}{1.10}, \\V{h1b_lo}{0.93} to \\V{h1b_hi}{1.65}): no cost was detected, but a cost larger than the margin could
not be excluded.
\\item Descriptive and exploratory evidence that the temperature dependence is the next thing to constrain: P's heat,
whose sign is not constrained, was negative in \\V{h3q_p_neg}{10} of \\V{h3_fits}{26} extrapolations, positive heats
removed its worst failure (post hoc), and the characteristic curves had the lowest median errors (descriptive).
\\end{enumerate}
""")
sub("S39 (other models' heat counts referred to the tables)", """The free-temperature network F-hard, which shares P's shape constraints, had
\\V{h3q_fhard_any}{23} fits with heats out of range. V-pen and V-none had similar counts (\\V{h3q_vp_any}{12} and
\\V{h3q_vn_any}{15} fits) and, in addition, undefined heats where their isotherms decreased (\\V{h3q_vp_und}{11} and
\\V{h3q_vn_und}{8} fits); C1 had \\V{h3q_c1_any}{2} such fits and A-hard none, because its heat is the vaporization
enthalpy plus a positive adsorption potential.""", """Models with a free temperature structure fared no better: F-hard,
which shares P's shape constraints, had \\V{h3q_fhard_any}{23} fits with heats out of range, and V-pen and V-none
\\V{h3q_vp_any}{12} and \\V{h3q_vn_any}{15}, with undefined heats besides where their isotherms decreased; C1 had
\\V{h3q_c1_any}{2} and A-hard none, because its heat is the vaporization enthalpy plus a positive adsorption potential
(Tables~\\ref{tab:cells} and S3).""")

block("T21 (Fig. 2 caption for the re-rendered figure: margin line, every cell in b)", "\\caption{\\textbf{Confirmatory verdicts.}", "\\label{fig:verdicts}",
"""\\caption{\\textbf{Confirmatory verdicts.} \\textbf{a}, Ratio of extrapolation errors $R = E_{\\mathrm{P}}/E_X$ (log
scale; below one, P is more accurate): Hodges--Lehmann estimate with exact \\V{ci_main}{95}\\% (thin) and
\\V{ci_aux}{90}\\% (thick) intervals over the \\V{n_conf}{13} materials; dots, single materials (open triangles,
COF-SO\\ID{\\textsubscript{3}}H); shading, the equivalence band \\V{sesoi_lo}{0.8} to \\V{sesoi_hi}{1.25}; dashed line,
the margin of the primary non-inferiority claim, which the upper \\V{ci_main}{95}\\% bound had to stay below. The open
diamond under the primary row is the post hoc check with every error replaced by its median over the seeds; below the
dashed rule, the descriptive comparison with F-hard (open circle). \\textbf{b}, Fraction of the \\V{h3_fits}{26}
extrapolation fits (E-high and E-low) with a violation inside the H3 domain, for every cell of the factorial grouped by
shape constraint, with Wilson \\V{ci_main}{95}\\% intervals; dotted line, the pre-registered \\V{h3_thr_pct}{20}\\%
threshold. Below the dashed line, post hoc, V-pen with the monotonicity weight chosen on the development materials
(Table~S9).}
""")

# ================================================================== ROUND 2 (2026-11-28/29): length <= 8,500 words
block("R2 S39 (Results: summary paragraph removed, it repeats the abstract)", "\\section{Results}", "\\subsection{The design and the run}",
"""\\section{Results}

""")
block("R2 S39 (design and run tightened)", "The models form a factorial of shape constraint (none, penalty, hard) and temperature structure (free in $\\C{1}/T$,\na van't Hoff", "\\begin{table}[t]\n\\caption{Models and labels",
"""The models form a factorial of shape constraint (none, penalty, hard) and temperature structure (free in $\\C{1}/T$,
a van't Hoff affinity per term, a characteristic curve), and P is its hard van't Hoff cell (Fig.~\\ref{fig:design},
Table~\\ref{tab:models}). E-high and E-low hold out a material's highest or lowest temperature, and I-mid a middle one;
hyperparameters were chosen beforehand on \\W{n_dev_word_l}{four} development materials, used only for tuning (Methods).
The error $E$ of a fit is the root-mean-square error (RMSE) of its held-out isotherm divided by $\\qref$, the
material's largest measured uptake up to $\\pss = \\V{rule2_cut}{0.90}$, given in \\% of $\\qref$; differences of
$\\log_{10} E$ are in decades. The confirmatory run produced \\V{n_records}{432} fits: \\V{n_cells_full}{11} models (the
nine cells, F-rel and C1) on \\V{n_conf}{13} materials and three tasks, and the Kirchhoff variant P-K on the
\\W{n_pk_mat_word}{one} material with at least four training temperatures, each from \\V{n_seeds_run}{5} seeds; the number
of failed fits was \\W{n_failed}{zero}. The pre-registered analysis and a second scorer, written separately from the
frozen text, gave the same ratios, intervals, adjusted $p$ values and admissibility classes.

""")
block("R2 S39 (H1: power detail kept in the Discussion only; COF/MOF split to Note S6)", "None of the four confirmatory comparisons separated P from its comparator (Fig.~\\ref{fig:verdicts}a;",
"\\begin{figure}[tbp]\n\\centering\n\\makebox[\\linewidth]{\\includegraphics{figures/fig_verdicts.pdf}}",
"""None of the four confirmatory comparisons separated P from its comparator (Fig.~\\ref{fig:verdicts}a;
$R = E_{\\mathrm{P}}/E_X$ is below one where P is more accurate). Against the penalty model V-pen, a relaxation of P's
function class (capacities free in sign, free exponents) with the shape conditions as a training penalty,
$R = \\V{h1b_R}{1.10}$ (exact \\V{ci_main}{95}\\% interval \\V{h1b_lo}{0.93} to \\V{h1b_hi}{1.65}; Holm-adjusted
$p = \\V{h1b_padj}{0.76}$ for the two-sided test of equal accuracy). The pre-registered claim that the hard constraints
cost less than \\V{sesoi_pct}{25}\\% in accuracy required the upper bound to fall below \\V{sesoi_hi}{1.25}; it did not,
so the claim is not supported (the upper \\V{ci_bonf}{98.75}\\% bound, with the family correction, is
\\V{h1b_hi9875}{3.08}). The interval includes both a small advantage for P and a substantial one for V-pen. Against the
hard characteristic curve A-hard, $R = \\V{h1c_R}{1.51}$ (\\V{h1c_lo}{0.84} to \\V{h1c_hi}{2.87}); against the
unconstrained network F-none, \\V{h1d_R}{0.63} (\\V{h1d_lo}{0.40} to \\V{h1d_hi}{1.22}); against dual-site Sips with van't
Hoff affinities (C1), \\V{h1e_R}{1.23} (\\V{h1e_lo}{0.92} to \\V{h1e_hi}{1.96}). All four Holm-adjusted $p$ values were
\\V{h1e_padj}{0.76}, because Holm's procedure never lets an adjusted value fall below an earlier one and the smallest
unadjusted value, \\V{h1_p_lo}{0.19}, times \\W{n_holm_word}{four} sets the level (unadjusted \\V{h1_p_lo}{0.19} to
\\V{h1_p_hi}{0.41}). Each verdict reads ``inconclusive at this sample size''.

One material dominates the spread. On COF-SO\\ID{\\textsubscript{3}}H, a COF carrying sulfonic acid groups, P's
extrapolation error was \\V{h1b_sulfo}{10.9}, \\V{h1c_sulfo}{9.9}, \\V{h1d_sulfo}{6.2} and \\V{h1e_sulfo}{8.6} times that
of V-pen, A-hard, F-none and C1, the largest ratio in every comparison (Table~S2). Over all \\V{n_conf}{13} materials,
P was more accurate than V-pen on \\V{h1b_nneg}{6}, than F-none on \\V{h1d_nneg}{8}, than C1 on \\V{h1e_nneg}{6} and than
A-hard on \\V{h1c_nneg}{5}; the pre-registered split into MOFs and COFs is in Table~S7 and Note~S\\snote{6}.

The descriptive comparison with the free-temperature network F-hard, which shares P's shape constraints but has no
temperature structure, favored P ($R = \\V{h1a_R}{0.49}$, \\V{h1a_lo}{0.33} to \\V{h1a_hi}{0.85}, unadjusted
$p = \\V{h1a_p}{0.027}$; \\V{h1a_nneg}{11} of \\V{n_conf}{13} materials), also on the \\W{n_3train_word}{two} materials
with at least three training temperatures ($R_m = \\V{h1a_mg}{0.28}$ for Mg-SU-102 and \\V{h1a_zn}{0.49} for
Zn\\ID{\\textsubscript{2}}(bptc)). Synthetic worlds showed that this comparison cannot fail with two training
temperatures (Note~S\\snote{1}), so it is a description, not a test of the temperature structure.

""")
block("R2 S39 (H3: refit location detail to Note S6)", "The penalties acted only within \\V{col_dt}{15}~K of the training\ntemperatures, whereas the H3 domain extends", "Because one weight multiplies both of V-pen's penalties",
"""Exact refits of the reported seeds (post hoc, \\V{x9_n}{156} refits) showed that the violations are not an artefact of
the penalties acting only within \\V{col_dt}{15}~K of the training temperatures: every violating fit of V-pen
(\\V{x9_vp_col}{9}) and V-none (\\V{x9_vn_col}{8}) violated inside the penalized range (Note~S\\snote{6}).

""")
block("R2 S39 (penalty-weight refits tightened)", "Because one weight multiplies both of V-pen's penalties", "The shape constraints do not cover the heat's sign,",
"""Because one weight multiplies both of V-pen's penalties and was chosen for accuracy, its violations might only mean
that the monotonicity penalty was too weak. Two exploratory refits, specified after the verdicts, tested this
(Table~S9). First, with the monotonicity penalty on its own weight, $\\C{10}^{\\V{vw_e1}{2}}$, $\\C{10}^{\\V{vw_e2}{4}}$ and
$\\C{10}^{\\V{vw_e3}{6}}$ times the tuned $\\lambda$, the violating fits fell from \\V{h3_vpen}{9} to \\V{vw_in1}{4},
\\V{vw_in2}{2} and \\V{vw_in3}{0} of \\V{h3_fits}{26} (at the heaviest weight none remained on the rest of the grid either),
while $R$ changed little (\\V{vw_R1}{1.07}, \\V{vw_R2}{1.09} and \\V{vw_R3}{1.12}; every \\V{ci_main}{95}\\% interval
contained one). Even then \\V{vw_strict3}{5} fits kept decreasing or negative points below the counting tolerance,
\\V{vw_zero3}{2} of them with the penalty exactly zero on its collocation points. That weight was found on the
confirmatory materials themselves. Second, a rule fixed before the development fits, but after the verdicts and these
refits, chose the smallest grid weight with no violation on the \\W{n_dev_word_l}{four} development materials
(\\V{vw_dev_v0}{2} of \\V{vw_dev_fits}{8} development extrapolations had violated at the tuned weight, none at any grid
weight): the lightest, $\\C{10}^{\\V{vw_sel_e}{2}}\\lambda$, which left violations in \\V{vw_sel_in}{4} of \\V{h3_fits}{26}
confirmatory extrapolations ($R = \\V{vw_sel_R}{1.07}$, \\V{vw_sel_lo}{0.91} to \\V{vw_sel_hi}{1.70};
Fig.~\\ref{fig:verdicts}b). This is a check of transfer from the development materials, not a blind test.

""")
block("R2 S39 (heat-range paragraph tightened; figure description to the caption)", "The shape constraints do not cover the heat's sign,", "\\begin{figure}[tbp]\n\\centering\n\\makebox[\\linewidth]{\\includegraphics{figures/fig_examples.pdf}}",
"""The shape constraints do not cover the heat's sign, and the pre-registered count of heats outside \\V{qst_lo}{0} to
\\V{qst_hi}{150}~kJ\\,mol$^{-1}$ over the evaluation grid, which reaches \\V{band_K}{20}~K beyond the measured
temperatures, shows it. P's heat was never undefined, but \\V{h3q_p_any}{14} of its \\V{h3_fits}{26} extrapolation fits
had grid points out of range (split post hoc: \\V{h3q_p_in}{13} inside the H3 domain; \\V{h3q_p_neg}{10} with negative
heats, \\V{h3q_p_negin}{9} of them inside the domain, and \\V{h3q_p_high}{6} above \\V{qst_hi}{150}~kJ\\,mol$^{-1}$,
\\V{h3q_p_both}{2} with both). The negative heats are the diagnostic part of this count. A heat above
\\V{qst_hi}{150}~kJ\\,mol$^{-1}$ near saturation is not by itself a defect of the model: for a term whose capacity falls
with temperature the Clausius--Clapeyron heat contains $RT^{2}\\alpha_k q_k/(\\partial q/\\partial s)$, with
$q_k = c_k\\sigma(g_k(s-\\theta_k))$ the uptake of that term (Methods), which grows without bound as the isotherm
flattens, as the pre-registration anticipated; the exact heat of a synthetic truth with capacity loss does the same
(\\V{x10_tc_n}{8} of the \\V{n_conf}{13} materials, at loadings of at least \\V{x10_tc_qrel}{0.73}~$\\qref$; post hoc,
Note~S\\snote{6}). Models with a free temperature structure fared no better: F-hard, which shares P's shape constraints,
had \\V{h3q_fhard_any}{23} fits with heats out of range, and V-pen and V-none \\V{h3q_vp_any}{12} and \\V{h3q_vn_any}{15},
with undefined heats besides where their isotherms decreased; C1 had \\V{h3q_c1_any}{2} and A-hard none, because its heat
is the vaporization enthalpy plus a positive adsorption potential (Tables~\\ref{tab:cells} and S3). In P's worst fit
(COF-SO\\ID{\\textsubscript{3}}H, E-high; Fig.~\\ref{fig:examples}b), the reported seed has a term with a negative heat
and a capacity rising with temperature, and its heat is negative over almost the whole loading window, while V-pen,
A-hard, C1 and the exploratory P-sign stay inside the range (Fig.~\\ref{fig:examples}d).

""")
sub("R2 S39 (figure detail moved into the Fig. 3 caption)", """\\textbf{c}, The V-pen fit whose held-out isotherm falls most below the""",
"""A-hard and F-none do not pass through the origin (no Henry limit), and A-hard rises steeply near
saturation, where the adsorption potential goes to zero. \\textbf{c}, The V-pen fit whose held-out isotherm falls most below the""")
block("R2 S39 (absolute errors: list left to Table 2; I-mid and equal-structure extras to Note S6)", "Table~\\ref{tab:cells} lists every model's median error over the \\V{h3_fits}{26}", "\\begin{table}[t]\n\\caption{Every model over the extrapolation fits",
"""Table~\\ref{tab:cells} lists every model's median error over the \\V{h3_fits}{26} extrapolation fits, its error ratio
against P and its violation and heat counts. The characteristic curves had the lowest median errors
(\\V{medE_apen}{5.9}\\% of $\\qref$ for A-pen, \\V{medE_ahard}{6.0}\\% for A-hard and \\V{cs_anone}{6.3}\\% for A-none), P
\\V{medE_p}{9.7}\\% and F-hard the largest (\\V{cs_fhard}{19.6}\\%). The table also gives a classical isostere
extrapolation, added after the verdicts: with no fitted model, $\\ln p$ at each loading is extrapolated linearly in
$\\C{1}/T$ to the held-out temperature (Clausius--Clapeyron at constant loading; Note~S\\snote{4}).

""")
block("R2 S39", "Predicting a middle temperature is easier: P's", "\\subsubsection*{Seed spread}",
"""Predicting a middle temperature was easier (P's median error in I-mid \\V{medI_p}{4.6}\\%); in that task P was
equivalent within the \\V{sesoi_pct}{25}\\% margin to V-pen and to C1 (descriptive; Note~S\\snote{6}).

\\subsubsection*{Constraints at equal structure}

Against V-none, the same model without its shape constraints, P's ratio was $R = \\V{dvn_R}{1.14}$ (\\V{dvn_lo}{0.94} to
\\V{dvn_hi}{1.50}), and its training loss was higher by a median factor of \\V{trainloss_ratio}{2.3} over the
\\V{trainloss_n}{39} fits: the constraints cost some fit to the training temperatures and bought no clear gain in
extrapolation. The comparisons with F-rel and P-K and the trend with extrapolation distance are in Note~S\\snote{6}.

""")
sub("R2 S39 (seed spread: per-model ranges in Table S4)", """The five seeds of a fit usually agreed: the median range of $\\log_{10} E$ over seeds was
\\V{seed_p}{0.04} decades for P, \\V{seed_vh_lo}{0.01} to \\V{seed_vh_hi}{0.13} for the other van't Hoff and
characteristic-curve models (V-pen, V-none, A-hard, A-pen, A-none and C1), and \\V{seed_f_lo}{0.18} to
\\V{seed_f_hi}{0.67} for the free networks (Table~S4). The exceptions are informative.""",
"""The five seeds of a fit usually agreed (median range of $\\log_{10} E$ \\V{seed_p}{0.04} decades for P, up to
\\V{seed_f_hi}{0.67} for the free networks; Table~S4), but the exceptions are informative.""")

block("R2 S39 (Discussion: shape constraints tightened)", "\\subsection{Shape constraints and penalties}", "\\subsection{Temperature dependence and the sign of the heat}",
"""\\subsection{Shape constraints and penalties}

The hard models never produced a decreasing or negative isotherm, as their construction guarantees, so the informative
half of the test is the penalty model. At the weight chosen for accuracy on the development materials
($\\lambda = \\V{lam_vpen}{0.001}$), V-pen violated in \\V{h3_vpen}{9} of \\V{h3_fits}{26} fits, no fewer than the same
function without a penalty (\\V{h3_vnone}{8}); as pre-registered, this is a statement about V-pen at that weight. The
post hoc refits show why a penalty is hard to arrange: a weight $\\C{10}^{\\V{vw_e3}{6}}$ times heavier removed every
counted violation without a clear change in the error ratio, but only a weight found on the confirmatory materials did
so, and the weight chosen on the development materials, where it removed all violations, left \\V{vw_sel_in}{4} of
\\V{h3_fits}{26}. A weight that is clean on the tuning materials need not be clean on new ones; in surrogates of MOF
water-adsorption beds, a physics-residual penalty likewise helped transfer at a small weight and hurt at larger
ones\\cite{batayhi2026}. A penalty also acts only at its collocation points, so even the heaviest weight left
sub-tolerance decreases. A hard constraint makes the property independent of these choices. Here it raised the training
loss by a median factor of \\V{trainloss_ratio}{2.3} over the unconstrained function without a clear change in
extrapolation error, and a cost of up to \\V{h1b_cost_pct}{65}\\% is not excluded. For a process model that integrates an
isotherm over a temperature swing, a non-monotone stretch can make an adsorber appear to release water on loading, an
error that only a dedicated check would reveal. The problem is not peculiar to learned models: the isosteres of the
classical isostere extrapolation crossed in \\V{iso_fold}{15} of \\V{h3_fits}{26} extrapolations.

""")
block("R2 S39 (Discussion: sign of the heat tightened)", "\\subsection{Temperature dependence and the sign of the heat}", "\\subsection{Interpreting the inconclusive accuracy comparison}",
"""\\subsection{Temperature dependence and the sign of the heat}

The shape constraints say nothing about how the isotherm moves with temperature. P's heats $Q_k$ and capacity
temperature coefficients $\\alpha_k$ were free in sign: in \\V{h3q_p_nega}{24} of its \\V{h3_fits}{26} extrapolation fits P
used a term whose capacity rises with temperature and in \\V{h3q_p_negq}{6} a term with a negative heat (refits, post
hoc), and its heat was negative somewhere on the grid in \\V{h3q_p_neg}{10}. On COF-SO\\ID{\\textsubscript{3}}H, P's five
seeds fitted the two training temperatures almost equally well (training losses within \\V{so3h_loss_spread}{9}\\%), and
the selection rule picked one with a negative heat and a capacity rising with temperature; V-pen, V-none and C1 have the
same sign freedom, but their reported seeds happened to extrapolate well there (V-pen, $E = \\V{vp_so3h_pct}{3.4}\\%$).
For water in rigid frameworks, whose adsorption is exothermic, $Q_k > \\C{0}$ and $\\alpha_k \\ge \\C{0}$ are natural
constraints that P lacks; with both, every term's affinity and capacity fall with temperature and the heat is positive by
construction. A recent sorption model makes the opposite choice, keeping its thermodynamic constraints as penalties and
bringing the temperature dependence in through input features\\cite{nooraiepour2026}; here, the free sign gave the worst
extrapolation. In an exploratory refit with the two sign constraints added and nothing else changed (P-sign; post hoc,
Methods), the COF-SO\\ID{\\textsubscript{3}}H error fell from $E = \\V{sulfo_sel_pct}{404}\\%$ to \\V{ps_so3h_pct}{5.6}\\%
(all five seeds \\V{ps_so3h_lo_pct}{5.6}\\% to \\V{ps_so3h_hi_pct}{17}\\%). P-sign was not better everywhere
(\\V{ps_482_pct}{60}\\% against \\V{p_482_pct}{9.3}\\% for P on COF-482-hydrazide in E-high; heats above
\\V{qst_hi}{150}~kJ\\,mol$^{-1}$ somewhere on the grid in \\V{ps_high}{8} of \\V{ps_fits}{26} extrapolations, where on the
grid not analyzed), and over all materials its error relative to P was \\V{ps_vs_p}{0.81} (\\V{ps_vs_p_lo}{0.54} to
\\V{ps_vs_p_hi}{1.05}; Note~S\\snote{6}). Most of its coefficients $\\alpha_k$ sat at the bound zero (\\V{ps_alpha0}{131} of
\\V{ps_alpha_n}{156}). Designed after the confirmatory results were known, from one failure, P-sign is a hypothesis for a
future pre-registered test, not a result of this one.

""")
block("R2 S39 (Discussion: inconclusive comparison without repeated numbers)", "\\subsection{Interpreting the inconclusive accuracy comparison}", "\\subsection{Temperature structure and the number of temperatures}",
"""\\subsection{Interpreting the inconclusive accuracy comparison}

The primary claim, non-inferiority of P within the \\V{sesoi_pct}{25}\\% margin, was not supported (upper bound
\\V{h1b_hi}{1.65} against \\V{sesoi_hi}{1.25}), so a cost above \\V{sesoi_pct}{25}\\% is not excluded; nor do the data
indicate one ($R = \\V{h1b_R}{1.10}$; P more accurate on \\V{h1b_nneg}{6} of \\V{n_conf}{13} materials). Even at the
planned spread of the per-material differences, \\V{h1b_sigma}{0.158} decades, the criterion would have been met under
equal accuracy with a probability of only \\V{ni_power_n}{0.51} (normal differences) to \\V{ni_power_t}{0.74}
(heavy-tailed; Note~S\\snote{1}), which is why the pre-registration made the estimates with their intervals the primary
result. The observed spread, \\V{h1b_sd_obs}{0.30} decades, comes almost entirely from COF-SO\\ID{\\textsubscript{3}}H
(without it, \\V{h1b_sd_wo}{0.13}); without that material the bound, over \\W{n_conf_less1}{twelve} materials, still
exceeds the margin (up to \\V{xl_h1b_hi}{1.35}), and the post hoc seed-median check meets it only by changing every error
of every model (Results). We report the pre-registered verdict and do not claim non-inferiority. The pre-registered
prediction that P would extrapolate better than F-none (H1d) was not confirmed either.

""")
block("R2 S39 (Discussion: temperature structure tightened)", "\\subsection{Temperature structure and the number of temperatures}", "\\subsection{Isosteric heat}",
"""\\subsection{Temperature structure and the number of temperatures}

The descriptive contrasts suggest, without testing it, that the temperature structure limits extrapolation more than the
shape constraints do (Table~\\ref{tab:cells}). Within the free-temperature column the hard constraints did not help:
F-hard had the largest median error of any model, \\V{cs_fhard}{19.6}\\%, against \\V{cs_fpen}{7.1}\\% for the penalized
network F-pen and \\V{medE_fnone}{10.8}\\% for F-none, and the free networks had the largest seed spread. The
characteristic curves had the lowest median errors, and the isostere extrapolation, a classical baseline with no fitted
model, could not be told apart from P ($R = \\V{iso_R}{1.10}$, \\V{iso_lo}{0.70} to \\V{iso_hi}{1.84}; post hoc), although
its isotherm decreased unless read from its monotone envelope (the running maximum of uptake over pressure). No
characteristic curve was invariant within the precision of its data (spread of $A(q)$ \\V{aq_lo}{0.025} to
\\V{aq_hi}{0.36}~kJ\\,mol$^{-1}$ across temperatures; ESI), yet over these short steps the characteristic curves had the
lowest errors: approximate invariance was enough, and these results give no reason to prefer a van't Hoff mixture over
this common temperature model for water in MOFs\\cite{liu2020}. \\W{n_two_train}{Eleven} of the \\V{n_conf}{13} materials
offer only two training temperatures in the extrapolation tasks; with two, fits of nearly equal training loss disagreed
by two orders of magnitude at a third temperature, as P's seeds did on COF-SO\\ID{\\textsubscript{3}}H. The number of
temperatures was not varied here, so its effect is an interpretation, not a result. Until it is tested on materials
measured at many temperatures, such as Mg-SU-102, learned isotherm models fitted to so few temperatures should report
the spread over restarts, and water isotherms measured at four or more temperatures, with deposited numbers, may matter
more for temperature extrapolation than any constraint tested here.

""")
block("R2 S39 (Discussion: isosteric heat tightened)", "\\subsection{Isosteric heat}", "\\subsection{Recommendations for learned isotherm models}",
"""\\subsection{Isosteric heat}

A model's isosteric heat is a temperature derivative of its isotherm, so it inherits the weaknesses of the temperature
structure. On the synthetic truths, where both models returned a heat, F-none's heat error was \\V{h2b_fac_lo}{7} to
\\V{h2b_fac_hi}{42} times P's (post hoc, failed tasks left out; with failed tasks ranked worst, as pre-registered, the
ratios are \\V{h2_fn_min}{0.007} to \\V{h2_fn_max}{0.056}), and the characteristic curve was far better on its own family
and \\V{h2_ah_fac_lo}{2.4} to \\V{h2_ah_fac_hi}{43} times worse elsewhere, because it fixes the heat to the vaporization
enthalpy plus the adsorption potential. P's median heat error per family was \\V{h2_p_fam_lo}{0.09} to
\\V{h2_p_fam_hi}{1.45}~kJ\\,mol$^{-1}$, including the two families outside its function class. The five truths, however,
all have positive heats and no capacity that rises with temperature, so the synthetic test could not expose the sign
freedom behind P's out-of-range heats on the real data, and no calorimetric heat exists for the confirmatory materials.

""")
sub("R2 S39 (Limitations: missed MOF-801 data, detail to Note S6)", """One data set was missed: MOF-801 was excluded
on the main-text figure of its study (seven points above zero humidity per temperature), but a supplementary figure of
the same study\\cite{kim2018} extends its isotherms at \\V{k18_lo}{15} to \\V{k18_hi}{65}~\\textdegree C to
\\V{k18_rh_lo}{80} to \\V{k18_rh_hi}{90}\\% relative humidity. It was found after the verdicts and was not digitized;
whether it would have passed the inclusion rules is open, because its points were not counted and the markers of two of
its temperatures largely overlap. The correction ledger records it.""", """One data set was missed: a supplementary
figure of the MOF-801 study\\cite{kim2018} extends its isotherms at \\V{k18_lo}{15} to \\V{k18_hi}{65}~\\textdegree C to
\\V{k18_rh_lo}{80} to \\V{k18_rh_hi}{90}\\% relative humidity; found after the verdicts and not digitized, it may or may
not have passed the inclusion rules (Note~S\\snote{6}; correction ledger).""")
sub("R2 S14 (consistent name)", """parameters include a heat and an expansion coefficient for each of its""", """parameters include a heat and a capacity temperature coefficient for each of its""")
sub("R2 S39 (Limitations: penalty comparator tightened)", """\\item \\emph{The penalty comparator.} V-pen differs from P in two ways, the penalty and a relaxed
function class (capacities free in sign and every exponent free), so the H1b comparison cannot separate the two; any
penalty comparator must relax the class (Methods).
As pre-registered, V-pen also took over the structure chosen on P's development error and tuned only its penalty
weight, whose \\V{n_lam}{7} values differed by at most \\V{lam_span}{0.09} decades in development error (Note~S\\snote{4});
if this favored P, it would make a non-inferiority finding optimistic, but it cannot have caused the inconclusive
verdict. The penalty weight was tuned and then fixed; an augmented Lagrangian, which raised constraint satisfaction
over a fixed weight in a related comparison\\cite{pavsek2026}, was not tested.""",
"""\\item \\emph{The penalty comparator.} V-pen differs from P in the penalty and in a relaxed function class
(capacities free in sign, every exponent free), and H1b cannot separate the two; any penalty comparator must relax the
class (Methods). As pre-registered, V-pen took over the structure chosen on P's development error and tuned only its
penalty weight, whose \\V{n_lam}{7} values differed by at most \\V{lam_span}{0.09} decades in development error
(Note~S\\snote{4}); this could make a non-inferiority finding optimistic but cannot have caused the inconclusive verdict.
An augmented Lagrangian, which raised constraint satisfaction over a fixed weight in a related
comparison\\cite{pavsek2026}, was not tested.""")

# ---- Methods
sub("R2 S39 (pre-registration: dated ledger entries to Note S5)", """from before the freeze and \\V{n_ledger_post}{10} numbered analyses added after the verdicts (Note~S\\snote{5}). Dated
entries record data availability, data curation and checks of the text against the code; among them are a frozen file
changed after the freeze and then restored (no run read it), a freeze test that had failed since the freeze, the missed
MOF-801 data, and a deviation of the code from the frozen text in where the penalties' collocation points lie.""",
"""from before the freeze, \\V{n_ledger_post}{10} numbered analyses added after the verdicts and dated entries on data
availability, curation and text-code checks (Note~S\\snote{5}).""")
sub("R2 S39 (absolute-pressure rationale to Note S7)", """ P is written in absolute pressure, the form in which van't Hoff affinities of Langmuir terms are
usually expressed; the relative-pressure representation is tested by the characteristic-curve column and by the
network F-rel. C1 is a two-term member of the same broad family with free exponents. Every model's equations and
tuned settings are in Note~S\\snote{4} and Table~S8.""", """ Every model's equations and tuned settings are in
Note~S\\snote{4} and Table~S8, and the choice of absolute pressure is discussed in Note~S\\snote{7}.""")
sub("R2 S39 (factorial restated once, in Table 1)", """The models form a factorial of shape constraint (none, penalty, hard) and temperature structure: a free network in
$\\C{1}/T$ (F), van't Hoff per term (V), or the temperature-invariant characteristic curve in $A$ (A). The nine cells
are F-none, F-pen and F-hard; V-none, V-pen and P (the hard van't Hoff cell); A-none, A-pen and A-hard. F-none and""",
"""The cells of the factorial are listed in Table~\\ref{tab:models}. F-none and""")
sub("R2 S39", """ A dual-site Sips model with van't Hoff affinities (C1) is
the classical comparator. Two further models are reported descriptively: F-rel, a network of
$(\\ln \\pss, \\C{1}/T)$, and P-K, P with a heat capacity per term.""", "")
sub("R2 S39 (synthetic-truth sentence stated once, in the next subsection)", """ Because no material here has a calorimetric water heat, the heat was tested on
synthetic isotherms with exact heats, built on every material's own temperatures and pressures from
\\W{n_truth_word}{five} truth families, with noise of \\V{sigma_pct}{0.4}\\% of $\\qref$.""", "")
block("R2 S39 (descriptive and sensitivity list to Note S7)", "\\subsection{Descriptive and sensitivity analyses}", "\\subsection{Analyses added after the verdicts}",
"""\\subsection{Descriptive and sensitivity analyses}

The descriptive comparisons, data set variants and the MOF-801 heat check fixed in advance are listed in
Note~S\\snote{7}.

""")

# ---- Introduction
sub("R2 S39 (Introduction tightened)", """ (their slope there is zero or infinite), in their usual forms their heats
diverge at low coverage,""", """, their heats diverge at low coverage in their usual forms,""")
sub("R2 S39", """ the Mg-SU-102 curves shift slightly toward lower energies as the temperature
rises\\cite{oppenheim2025}, and""", "")
sub("R2 S39", """a neural ordinary differential equation learns $\\mathrm{d}q/\\mathrm{d}p$ at one temperature, observes monotonicity
without imposing it, and predicts the heat with a second network\\cite{lin2025}, and a zeolite study joined a learned
loading at \\V{l04_T}{300}~K and an independently learned heat through an integrated Clausius--Clapeyron step with a heat
that depends on loading but not on temperature\\cite{daou2024}. A physics-constrained network for propylene/propane
separation in MOFs matches the accuracy of conventional models with a small fraction of their training data and is
reported to extrapolate well\\cite{huan2026}.""", """a neural ordinary differential equation learns $\\mathrm{d}q/\\mathrm{d}p$ at one temperature and predicts the heat
with a second network\\cite{lin2025}, and a zeolite study joined a learned loading at \\V{l04_T}{300}~K and an
independently learned heat through an integrated Clausius--Clapeyron step\\cite{daou2024}. A physics-constrained network
for propylene/propane separation in MOFs is reported to extrapolate well\\cite{huan2026}.""")
sub("R2 S39", """ Every defect found in the design, code or data is recorded in a public
correction ledger.""", "")

sub("R2 S39 (moved from the main text: subgroups, refit locations, I-mid, F-rel, P-K, distance trend, seed ranges)", "\\paragraph{P-sign against the other models (exploratory, X-6).}",
r"""\paragraph{Accuracy by class (pre-registered subgroups, estimates only).} With \V{n_mof}{5} MOFs and \V{n_cof}{8}
COFs, the ratio against V-pen was similar for the two ($R = \V{h1b_R_mof}{1.09}$ and \V{h1b_R_cof}{1.10}). Relative to
P, the characteristic curve was more accurate on the COFs ($R = \V{cls_h1c_cof}{2.67}$) than on the MOFs
(\V{cls_h1c_mof}{0.69}), and the generic network and C1 were also relatively more accurate on the COFs (Table~S7);
these subgroup estimates have no intervals, and class is confounded with source paper.

\paragraph{Where the violations lie (post hoc, X-9).} Of the violating fits, \W{x9_vp_strip}{zero} of V-pen's violated
only beyond the penalized range, and only \W{x9_fp_strip}{one} fit of F-pen, \W{x9_ap_strip}{one} of A-pen and
\W{x9_fn_strip}{one} of F-none.

\paragraph{Interpolation and further descriptive comparisons.} In I-mid (descriptive and unadjusted, with code written
after the verdicts) P and V-pen were equivalent within the \V{sesoi_pct}{25}\% margin ($R = \V{im_h1b_R}{1.02}$,
\V{im_h1b_lo}{0.91} to \V{im_h1b_hi}{1.20}), as were P and C1 ($R = \V{im_h1e_R}{1.00}$, \V{im_h1e_lo}{0.92} to
\V{im_h1e_hi}{1.13}); against A-hard the comparison was inconclusive ($R = \V{im_h1c_R}{0.78}$, \V{im_h1c_lo}{0.62} to
\V{im_h1c_hi}{1.02}). In the extrapolation tasks, against the relative-pressure network F-rel, $R = \V{dfr_R}{1.13}$
(\V{dfr_lo}{0.70} to \V{dfr_hi}{1.89}); on Mg-SU-102, the one material with enough temperatures for the Kirchhoff
variant, P's error was \V{pk_R}{0.74} times that of P-K. The per-material differences showed no clear trend with the
distance of the held-out temperature from the training temperatures (Spearman correlations \V{rho_lo}{-0.16} to
\V{rho_hi}{0.26} across the four comparisons, $n = \V{n_conf}{13}$). The median seed range was \V{seed_vh_lo}{0.01} to
\V{seed_vh_hi}{0.13} decades for the van't Hoff and characteristic-curve models other than P and from
\V{seed_f_lo}{0.18} decades for the free networks (Table~S4).

\paragraph{P-sign against the other models (exploratory, X-6).}""", ESI)
sub("R2 S39 (dated ledger entries, from Methods)", "\\section*{Note~S\\snote{6}: Further descriptive and post hoc results}",
r"""Dated ledger entries record data availability, data curation and checks of the text against the code; among them
are a frozen file changed after the freeze and then restored (no run read it), a freeze test that had failed since the
freeze, the missed MOF-801 data, and a deviation of the code from the frozen text in where the penalties' collocation
points lie.

\section*{Note~S\snote{6}: Further descriptive and post hoc results}""", ESI)
sub("R2 S39 (MOF-801 missed data, detail from the Limitations)", "isotherms further (main text, Limitations).",
"""isotherms further (main text, Limitations): MOF-801 was excluded on the main-text figure of its study, and whether
the supplementary data would have passed the inclusion rules is open, because their points were not counted and the
markers of two of its temperatures largely overlap.""", ESI)
sub("R2 S39 (new Note S7: methods detail moved from the main text)", "\\input{refs_esi_v2.tex}", r"""\section*{Note~S\snote{7}: Descriptive and sensitivity analyses fixed in advance; model representation}

Fixed in advance and reported without a hypothesis: the interpolation task; P against V-none (the pure effect of the
constraints at equal structure), against F-hard (rigid against free temperature dependence), against the multilayer
perceptron and against the Kirchhoff variant of P; MOFs and COFs separately; the error against the distance of the
held-out temperature from the nearest training temperature; and the spread of the characteristic curve across
temperatures. The H1 comparisons were repeated on the data sets given by earlier versions of the coverage rule, by no
coverage rule and by a \V{minpts7}{7}-point rule (\V{var_n1}{6}, \V{var_n2}{9}, \V{var_n3}{23} and \V{var_n4}{14}
materials), on Co$_2$Cl$_2$(BTDD) from its characteristic curves, and on \W{n_perturb_word}{two} perturbed copies of
the data in which every digitized isotherm is shifted in $\pss$ by $\pm\V{perturb}{0.002}$, the largest systematic
shift measured in the digitization benchmark. For MOF-801, which has a calorimetric integral heat\cite{kim2016}, P,
V-pen, A-hard, F-none and C1 were each fitted to all \W{mof_nT}{five} temperatures of its isotherms\cite{kim2018} (the
\V{minpts7}{7}-point data set), and each model's $\Qst$ at \V{mof_T}{30}~\textdegree C was averaged over the states of
a pressure grid uniform in $\ln p$ whose model uptake lies in the narrow loading window of the calorimetric measurement
(an arithmetic mean over states, not a loading-weighted integral), for comparison with its integral value.

P is written in absolute pressure, the form in which van't Hoff affinities of Langmuir terms are usually expressed; the
relative-pressure representation is tested by the characteristic-curve column and by the network F-rel. C1 is a
two-term member of the same broad family with free exponents.

\input{refs_esi_v2.tex}""", ESI)
sub("R2 (contents line)", "further descriptive and post hoc\nresults); references.", "further descriptive and post hoc\nresults; analyses fixed in advance and model representation); references.", ESI)
sub("R2 (contents line)", "Notes S1--S6 (synthetic", "Notes S1--S7 (synthetic", ESI)

sub("R2 (ESI footnote lists Note S7)", """the analyses added after the verdicts and
further post hoc results (Notes S1--S6).""", """the analyses added after the verdicts,
further post hoc results and analyses fixed in advance (Notes S1--S7).""")

sub("R2 S39 (Introduction: water-ML examples condensed)", """; for water, adsorption properties were predicted from
structural and chemical features with the operating conditions as inputs\\cite{zhang2023}, and water isotherms from
pressure and structural properties\\cite{liu2023}.""", """; water adsorption properties and isotherms have also been
predicted with the operating conditions as inputs\\cite{zhang2023,liu2023}.""")
sub("R2 S39 (Introduction: one classical example fewer)", """ A physics-based alternative is classical density functional theory
with PC-SAFT; from a single isotherm, it extrapolated isotherms of N$_2$, CH$_4$ and CO$_2$ in MOFs to other
temperatures better than Langmuir or T\\'{o}th models did\\cite{mayer2024}.""", """ Classical density functional theory with PC-SAFT,
from a single isotherm, extrapolated gas isotherms in MOFs in temperature better than Langmuir or T\\'{o}th
models\\cite{mayer2024}.""")
sub("R2 S39 (Introduction: symbolic-regression cost clause dropped)", """, depending on
the data set, while checking the constraints raised the computational cost about tenfold\\cite{fox2024}.""", """, depending on
the data set\\cite{fox2024}.""")
sub("R2 S39 (Results H2: failure definition left to Methods)", """ tasks (a task fails if a compared heat is undefined, if fewer than \\V{h2_min_states}{3}
states fall in the loading window, or if the truth cannot reach the model's loading; Methods).""", """ tasks (failure
defined in Methods).""")
block("R2 S39 (exploratory checks tightened)", "\\subsubsection*{Exploratory checks of the primary comparison}", "\\subsubsection*{Sensitivity to the data set}",
"""\\subsubsection*{Exploratory checks of the primary comparison}

Added after the verdicts because of the seed spread (post hoc): with each fit's error replaced by its median over the
five seeds, for every model, the ratio against V-pen was $R = \\V{xm_h1b_R}{1.00}$ (\\V{xm_h1b_lo}{0.90} to
\\V{xm_h1b_hi}{1.24}), inside the non-inferiority margin; with COF-SO\\ID{\\textsubscript{3}}H left out and the selected
seeds kept, $R = \\V{xl_h1b_R}{1.05}$ (\\V{xl_h1b_lo}{0.91} to \\V{xl_h1b_hi}{1.35}), above it. The seed-median check
changes the error of every fit of every model, so it cannot replace the pre-registered selection rule, and the
pre-registered verdict stands.

""")
sub("R2 S39 (Methods: calorimetric-source sentences condensed)", """ For the MOFs in our data set our search found one verified
calorimetric source, thermogravimetric and calorimetric (DSC) measurements on MOF-801 that give an integral heat and,
under an assumed internal energy of the adsorbed water, heats as a function of uptake at \\V{k16_T1}{30} and
\\V{k16_T2}{100}~\\textdegree C\\cite{kim2016}; for COFs it found none.""", """ For the MOFs in our data set our search
found one verified calorimetric source, DSC measurements on MOF-801 with an integral heat and, under an assumed internal
energy of the adsorbed water, heats at \\V{k16_T1}{30} and \\V{k16_T2}{100}~\\textdegree C\\cite{kim2016}; for COFs it
found none.""")
sub("R2 S39 (Methods admissibility: prediction stated once)", """ The pre-registered prediction is that penalties leave
violations that the hard constraints remove: V-pen has at least one violating fit and P has none. It concerns V-pen
at the penalty weight chosen for accuracy on the development set ($\\lambda = \\V{lam_vpen}{0.001}$), not penalties
at every weight. By construction P cannot violate; a violating fit of P would be a bug and halts the analysis.""",
""" The pre-registered prediction, at least one violating fit for V-pen at its accuracy-tuned weight and none for P,
concerns V-pen at that weight, not penalties at every weight; a violating fit of P would be a bug and halts the
analysis.""")
sub("R2 S39 (Methods digitization condensed)", """Vector figures were read from the PDF drawing commands and raster
figures by template matching with the figure's own marker footprint; no physical prior was used to filter points. The
method was validated against published numeric data before any fit:""", """Vector figures were read from the PDF
drawing commands and raster figures by template matching, without any physical prior, and the method was validated
against published numeric data before any fit:""")
sub("R2 S39 (Conclusions tightened)", """\\item A far heavier penalty weight removed the violations only when it was found on the confirmatory materials; chosen on
the development materials, it left violations in \\V{vw_sel_in}{4} of \\V{h3_fits}{26} extrapolations (post hoc). The
hard constraints give the guarantee without that choice.""", """\\item A penalty weight that removed the violations had
to be found on the confirmatory materials; chosen on the development materials, it left \\V{vw_sel_in}{4} of
\\V{h3_fits}{26} (post hoc). The hard constraints give the guarantee without that choice.""")
sub("R2 S39", """\\item The shape constraints left the temperature dependence free in sign: P's heats left the range \\V{qst_lo}{0} to \\V{qst_hi}{150}~kJ\\,mol$^{-1}$ in
\\V{h3q_p_any}{14} of \\V{h3_fits}{26} extrapolations, \\V{h3q_p_neg}{10} times with negative values, and positive heats removed
its worst failure (post hoc).""", """\\item The shape constraints left the temperature dependence free in sign: P's heat
was negative in \\V{h3q_p_neg}{10} of \\V{h3_fits}{26} extrapolations (within a pre-registered count of \\V{h3q_p_any}{14}
outside \\V{qst_lo}{0} to \\V{qst_hi}{150}~kJ\\,mol$^{-1}$), and positive heats removed its worst failure (post hoc).""")
sub("R2 S39 (Limitations: applicability tightened)", """beyond the nearest training temperature, mostly from two training temperatures; these steps are much shorter than
the swings of the adsorption cycles that motivate the study. The results therefore apply to extrapolations of""",
"""beyond the nearest training temperature, much shorter than the swings of the adsorption cycles that motivate the
study. The results therefore apply to extrapolations of""")

block("R2 S39 (two short descriptive checks merged; detail in Note S6)", "\\subsubsection*{Comparison with a calorimetric heat}", "\\section{Discussion}",
"""\\subsubsection*{Calorimetric heat and step position}

For MOF-801, the only material our search found with multi-temperature water isotherms and a calorimetric water heat
(an integral \\V{mof_dsc}{53.3}~kJ\\,mol$^{-1}$ at \\V{mof_T}{30}~\\textdegree C\\cite{kim2016}), the five models of the
pre-registered descriptive check gave \\V{mof_lo}{48.5} to \\V{mof_hi}{54.1}~kJ\\,mol$^{-1}$ (P, \\V{mof_p}{51.0}); one
integral value from another sample cannot rank the models (Note~S\\snote{6}). The relative pressure of the uptake step at
the held-out temperature, declared in advance with its script written after the verdicts (descriptive), was predicted with median errors of
\\V{step_vp}{0.011} to \\V{step_p}{0.014} by the structured models and \\V{step_fn}{0.028} and \\V{step_fh}{0.059} by the
free-temperature networks (\\V{step_n}{156} refits; Note~S\\snote{6}).

""")
sub("R2 S39 (neighbouring fields condensed)", """Neighboring fields already build thermodynamic structure into learned
models this way: a learned free energy gives fluid properties with exact Maxwell relations\\cite{rosenberger2022};
networks for the excess Gibbs energy of mixtures replaced a Gibbs--Duhem penalty\\cite{rittig2023} by
construction\\cite{rittig2024,specht2024} and obtain the excess enthalpy from its temperature derivative through the
Gibbs--Helmholtz relation\\cite{hoffmann2026}; graph models with a Gibbs--Helmholtz form of the temperature dependence
built into their output predict activity coefficients at infinite dilution\\cite{sanchezmedina2023,wang2026jcim}; and a
learned density functional has produced an isotherm of a Lennard-Jones fluid in a model pore\\cite{cheng2026}.""",
"""Neighboring fields already build thermodynamic structure into learned models this way: learned free energies with
exact Maxwell relations\\cite{rosenberger2022}, excess Gibbs energies that replaced a Gibbs--Duhem
penalty\\cite{rittig2023} by construction\\cite{rittig2024,specht2024} and give the excess enthalpy through the
Gibbs--Helmholtz relation\\cite{hoffmann2026}, graph models with a Gibbs--Helmholtz temperature dependence built into
their output\\cite{sanchezmedina2023,wang2026jcim}, and a learned density functional that produced an isotherm in a
model pore\\cite{cheng2026}.""")
sub("R2 S39 (manifest parenthesis condensed)", """(the text, the data,
the tuned configurations and the fits behind them, the synthetic-world and power results, and every script that
builds, fits or scores, including a second scorer written separately from the frozen text by an AI agent, Claude, without importing the
first's code)""", """(text, data, tuned configurations, synthetic-world and power results, and every script that builds,
fits or scores, including a second scorer written separately from the frozen text by an AI agent, Claude, without
importing the first's code)""")
sub("R2 S39 (statistics: synthetic-world summary condensed; detail in Note S1)", """ Before the
freeze, the power of each verdict was simulated with the analysis code itself, and the whole pipeline was run on
\\W{n_worlds_word}{five} synthetic worlds, with an expected outcome written for each before it ran, to show which
verdicts can fail (Note~S\\snote{1}). \\W{n_missed_word}{Three} of the expectations were missed and are
reported as missed, and the comparison of a free with a van't Hoff temperature dependence was made descriptive
because it could not fail. The failure direction of the primary comparison (penalty better) could not be produced either: in a world built for the penalty
model to win, P was not worse, and the rival claim that penalties suffice for accuracy predicts the same
equivalence, so accuracy alone cannot separate hard constraints from penalties; admissibility (H3) is the
comparison that can (Note~S\\snote{1}).""", """ Before the freeze, the power of each verdict was simulated with the analysis
code, and the whole pipeline was run on \\W{n_worlds_word}{five} synthetic worlds with an expected outcome written for
each (Note~S\\snote{1}). \\W{n_missed_word}{Three} expectations were missed and are reported; the comparison with F-hard
was made descriptive because it could not fail; and P was not worse even in a world built for the penalty model to win,
so accuracy alone cannot separate hard constraints from penalties; admissibility (H3) is the comparison that can.""")
sub("R2 S39 (open question condensed)", """Two parts of the construction can also act separately: the shape constraint fixes
monotonicity and the Henry limit, while the temperature structure (a van't Hoff affinity per term, a free dependence on
$\\C{1}/T$, or a characteristic curve) decides how the isotherm moves between temperatures.""", """The shape constraint
(monotonicity, Henry limit) and the temperature structure, which decides how the isotherm moves between temperatures,
can act separately.""")

block("R2 S39 (recommendations tightened; all six kept)", "\\subsection{Recommendations for learned isotherm models}", "\\subsection{Limitations}",
"""\\subsection{Recommendations for learned isotherm models}

For anyone who builds or evaluates a learned isotherm model fitted to few temperatures, the study suggests six
practices:
\\begin{enumerate}
\\item Count shape violations on a grid finer than any penalty's collocation points, and report the count: a penalty
weight chosen for accuracy left violations in a third of the fits (pre-registered), and one chosen on tuning materials
that showed no violations did not transfer to new ones (post hoc).
\\item Where a guarantee is wanted, build the property into the model; no accuracy cost was detected here, although one
of up to \\V{h1b_cost_pct}{65}\\% could not be excluded (pre-registered).
\\item Constrain the temperature dependence as well, at least the sign of the heats; the shape constraints alone allowed
P's worst failure (post hoc).
\\item Report the spread of the held-out error over restarts; with two training temperatures it can exceed two orders of
magnitude (descriptive; Table~S4).
\\item Compare with the characteristic curve, which had the lowest median error here (descriptive), and with a classical
isostere extrapolation, which could not be told apart from P (post hoc).
\\item Fix the comparison, its margin and the words of each outcome before the confirmatory fits, and check on synthetic
data whether each verdict can fail (Note~S\\snote{1}).
\\end{enumerate}

""")
sub("R2 S39 (exclusions tightened)", """\\item \\emph{Exclusions.} Occlusion of markers excluded several data sets, and the excluded materials may differ from
the included ones; because occlusion happens where isotherms coincide in relative pressure, close to where the
characteristic curve holds, the exclusion may have removed materials favorable to A-hard, which remains a caveat on
that comparison. The pre-registered check found the excluded materials less, not more, invariant""",
"""\\item \\emph{Exclusions.} Occlusion of markers excluded several data sets; because occlusion happens where isotherms
coincide in relative pressure, close to where the characteristic curve holds, the exclusion may have removed materials
favorable to A-hard. The pre-registered check found the excluded materials less, not more, invariant""")
sub("R2 S39 (contribution 1 tightened)", """\\item A benchmark protocol for constraint strategies in learned models of scientific data: a pre-registered factorial
design; synthetic worlds (simulated data sets with known truths) that checked, before the confirmatory fits, whether
each verdict could fail, with the result reported where it could not; the power at the margin; scoring by the frozen
analysis code and by a second scorer written separately from the frozen text; and a public record of every deviation.""",
"""\\item A benchmark protocol for constraint strategies in learned models of scientific data: a pre-registered factorial
design; synthetic worlds (simulated data sets with known truths) that checked beforehand whether each verdict could
fail; the power at the margin; a second scorer written separately from the frozen text; and a public record of every
deviation.""")
sub("R2 S39 (template paragraph tightened)", """Beyond
water sorbents, the study is a template for testing a constraint strategy: a margin and verdict words fixed in
advance, synthetic worlds that show which verdicts can fail, a second scorer written separately, and admissibility
counted on a grid finer than the penalty's collocation points. The Discussion turns the results into six practices for
anyone who builds or evaluates a learned model fitted to few conditions.""", """Beyond
water sorbents, the protocol, with admissibility counted on a grid finer than the penalty's collocation points, is a
template for testing a constraint strategy, and the Discussion turns the results into six practices for learned models
fitted to few conditions.""")

sub("R2 S39 (software sentence tightened)", """ All are open-source packages
installed from the Python Package Index (\\url{https://pypi.org}); the exact versions of the fitting and digitization packages are in requirements-lock.txt,
part of the frozen manifest. """, """ Exact versions are in
requirements-lock.txt, part of the frozen manifest. """)
sub("R2 S39 (curation sources tightened)", """The confirmatory
data come from published
studies\\cite{hanikel2019,taylor2012,nguyen2020,nguyen2022,schweng2024,rieth2017,tan2021,oppenheim2025,grunenberg2023,lin2006}
(the COF-SO\\ID{\\textsubscript{3}}H isotherms were digitized from the supporting
information of the article's preprint\\cite{schweng2023pre}), and the development data from two further
studies\\cite{rezk2012,cadiau2015} and from one of the confirmatory studies\\cite{tan2021}; Table~S1 gives the source of
each material and Fig.~S1 shows the data.""", """The confirmatory
data come from published
studies\\cite{hanikel2019,taylor2012,nguyen2020,nguyen2022,schweng2024,rieth2017,tan2021,oppenheim2025,grunenberg2023,lin2006,schweng2023pre}
and the development data from three\\cite{rezk2012,cadiau2015,tan2021}; Table~S1 gives the source of each material and
Fig.~S1 shows the data.""")
sub("R2 S39 (digitization sentence tightened)", """Vector figures were read from the PDF
drawing commands and raster figures by template matching, without any physical prior, and the method was validated
against published numeric data before any fit:""", """Vector figures were read from the PDF
drawing commands and raster figures by template matching, without any physical prior; against published numeric data,""")

sub("R2 S39 (statistics wording tightened)", """was tested with the exact two-sided Wilcoxon signed-rank test, the test
recommended for comparing two methods over several data sets\\cite{demsar2006}, with Holm correction""", """was tested with the exact two-sided Wilcoxon signed-rank test\\cite{demsar2006}, with Holm correction""")
sub("R2 S39 (interval assumption tightened)", """reported as the error ratio $R = \\C{10}^{d}$; these intervals need no
parametric form but assume that $d_m$ is symmetric about its median, so percentile bootstrap intervals, which do not,
are given in Table~S7.""", """reported as the error ratio $R = \\C{10}^{d}$; these intervals assume that $d_m$ is
symmetric about its median, so percentile bootstrap intervals are given in Table~S7.""")
sub("R2 S39 (SESOI sentence tightened)", """fixed in advance as equivalence testing requires\\cite{lakens2017} and
in line with protocols for practically significant method comparisons in molecular machine learning\\cite{ash2025}.""",
"""fixed in advance, as equivalence testing requires\\cite{lakens2017} and method-comparison protocols
recommend\\cite{ash2025}.""")
sub("R2 S39 (collocation deviation sentence tightened)", """The pre-registered text placed the collocation points of the penalties in the
same domain, but the frozen code placed them within \\V{col_dt}{15}~K of the training temperatures (Models); the ledger
records this deviation, and a post hoc analysis (X-9) locates the violations (Results).""", """The frozen code placed the
penalties' collocation points within \\V{col_dt}{15}~K of the training temperatures rather than in this domain, as the
pre-registered text said; the ledger records this deviation, and X-9 locates the violations (Results).""")

sub("R2 S39 (conclusions tail tightened)", """temperatures for most materials and no calorimetric heat for the confirmatory set; whether more measured
temperatures improve extrapolation was not tested here, and water isotherms measured at more temperatures are what
would test it.""", """temperatures for most materials and no calorimetric heat for the confirmatory set; isotherms measured at
more temperatures would test whether extrapolation improves with them.""")
sub("R2 S39 (conclusion 5 tightened)", """The signs of the heats and capacity temperature coefficients are the next thing to constrain, a hypothesis for a future
pre-registered test.""", """Constraining the signs of the heats and capacity temperature coefficients is a hypothesis for a
future pre-registered test.""")

sub("R2 S39 (applicability sentence tightened)", """beyond the nearest training temperature, much shorter than the swings of the adsorption cycles that motivate the
study. The results therefore apply to extrapolations of
\\V{step_lo}{5} to \\V{step_hi}{25}~K from two to""", """beyond the nearest training temperature, much shorter than the swings of adsorption cycles. The results
therefore apply to such extrapolations from two to""")
sub("R2 S39 (sample sentence tightened)", """The confirmatory set has \\V{n_conf}{13} materials, the number of MOFs and COFs with
water isotherms at three or more temperatures that passed our inclusion rules, and most of the isotherms were
digitized from published figures.""", """The \\V{n_conf}{13} confirmatory materials are all the MOFs and COFs with
water isotherms at three or more temperatures that passed our inclusion rules, most of them digitized from figures.""")
sub("R2 S39 (few-temperatures sentence tightened)", """Two
isotherms fix how their sum moves between the two temperatures but hardly how that movement is shared among the
terms. Different sharings extrapolate differently; this is the mechanism behind the seed spread on
COF-SO\\ID{\\textsubscript{3}}H.""", """Two
isotherms fix how their sum moves between the temperatures but hardly how that movement is shared among the terms,
and different sharings extrapolate differently, the mechanism behind the seed spread on COF-SO\\ID{\\textsubscript{3}}H.""")

sub("R2 Fig1 (caption matches the redrawn panel a)", """the three properties in the box hold for every parameter
value.""", """the three properties in the box hold for every parameter
value, and the box notes that the sign of the heat is not constrained.""")


def apply(text, edits, log, name):
    for ids, kind, a, b, new in edits:
        if kind == "suball":
            n = text.count(a)
            if n != b:
                raise SystemExit(f"[{name}] {ids}: expected {b} occurrences, found {n}: {a[:90]!r}")
            text = text.replace(a, new)
        elif kind == "sub":
            n = text.count(a)
            if n != 1:
                raise SystemExit(f"[{name}] {ids}: old text found {n} times: {a[:90]!r}")
            text = text.replace(a, new)
        else:
            i = text.find(a)
            if i < 0 or text.count(a) != 1:
                raise SystemExit(f"[{name}] {ids}: start anchor found {text.count(a)} times: {a[:90]!r}")
            j = text.find(b, i + len(a))
            if j < 0:
                raise SystemExit(f"[{name}] {ids}: end anchor not found after start: {b[:90]!r}")
            text = text[:i] + new + text[j:]
        log.append(f"{name}\t{ids}\t{kind}")
    return text


if __name__ == "__main__":
    p1 = os.path.abspath(sys.argv[1])
    log = []
    m = apply(open(os.path.join(p1, "main_dd.tex"), encoding="utf-8").read(), MAIN, log, "main")
    e = apply(open(os.path.join(p1, "esi_dd.tex"), encoding="utf-8").read(), ESI, log, "esi")
    open(os.path.join(SRC, "main_v2.tex"), "w", encoding="utf-8", newline="\n").write(m)
    open(os.path.join(SRC, "esi_v2.tex"), "w", encoding="utf-8", newline="\n").write(e)
    open(os.path.join(HERE, "edits_v2_log.txt"), "w", encoding="utf-8").write("\n".join(log) + "\n")
    print(f"{len(MAIN)} main edits, {len(ESI)} ESI edits applied")
