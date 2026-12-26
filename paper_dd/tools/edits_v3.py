"""Version 3 of the Digital Discovery text (2026-12-26): framing changes after an editor-style review. No result changes.

Every replacement must match exactly once (whitespace-insensitive), otherwise nothing is written.
    python paper_dd/tools/edits_v3.py
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)

MAIN = []
def E(old, new):
    MAIN.append((old, new))

# ---------------------------------------------------------------- abstract
ABSTRACT = r"""\begin{abstract}
Physical laws can be built into machine-learning models or added to the training loss as penalties. Which works better
when a model must extrapolate remains open. Here we compare the two in a pre-registered benchmark with a fixed
equivalence margin. Learned and classical models, each fitted to one of \V{n_conf}{13} metal-organic and covalent organic
frameworks, predicted its water isotherm at the highest or lowest measured temperature,
\V{step_lo}{5}--\V{step_hi}{25}~K outside the training range. A potential-based mixture model, monotone by construction,
never predicted falling or negative uptake; its penalty-trained counterpart did in \V{h3_vpen}{9} of \V{h3_fits}{26}
extrapolations at its accuracy-tuned weight, and in \V{vw_sel_in}{4} at a weight chosen post hoc on separate development
materials. The guarantee does not need a new model: a classical dual-site Sips model, also monotone by construction, had
no violation either. Accuracy could not be separated: the error ratio was \V{h1b_R}{1.10} (\V{ci_main}{95}\% confidence
interval \V{h1b_lo}{0.93}--\V{h1b_hi}{1.65}) against the penalty model and \V{h1e_R}{1.23}
(\V{h1e_lo}{0.92}--\V{h1e_hi}{1.96}) against Sips, so a cost above the \V{sesoi_pct}{25}\% margin was not excluded.
Characteristic-curve models had the lowest median errors (descriptive). Shape constraints leave the temperature
dependence free: the constrained model's isosteric heat was negative in \V{h3q_p_neg}{10} of \V{h3_fits}{26}
extrapolations, and on one material, restarts with training losses within \V{so3h_loss_spread}{9}\% of each other gave
held-out errors from \V{sulfo_seed_lo_pct}{3.5}\% to \V{sulfo_seed_hi_pct}{770}\% of the largest uptake (both post hoc).
Monotonicity is thus easy to guarantee; the results point to the temperature dependence as what to constrain next.
\end{abstract}"""

# ---------------------------------------------------------------- introduction
E(r"""Invariance is usually shown by overlaying curves, without a
quantitative error, and it is not exact: MOF-303 loses""",
r"""Early work on the theory had already examined the error of assuming invariance and concluded that, although many systems
violate it, calculations that postulate it can still give satisfactory results\cite{bering1972}. Today invariance is
usually shown by overlaying curves, without a quantitative error; a study of cement--salt composites is an exception
that compared curves extrapolated to a higher temperature with measured points\cite{mondello2026}. The invariance is not
exact: MOF-303 loses""")

E(r"""its van't Hoff temperature dependence
enters through input features, not through the structure of the model\cite{nooraiepour2026}. A penalty-trained""",
r"""its van't Hoff temperature dependence
enters through input features, not through the structure of the model\cite{nooraiepour2026}. In a related preprint the same
authors argue that such thermodynamic constraints should stay soft, because a single equilibrium constant may not
describe a heterogeneous surface and a network should be free to learn the temperature dependence of each
sample\cite{nooraiepour2026arxiv}. A penalty-trained""")

E(r"""an augmented Lagrangian improved the soft
constraint's consistency over a fixed penalty weight\cite{pavsek2026}. In predicting""",
r"""an augmented Lagrangian improved the soft
constraint's consistency over a fixed penalty weight\cite{pavsek2026}. That study is the closest to ours; it tests on
molecules not seen in training and imposes an exact relation between predicted properties, whereas here the held-out
quantity is a temperature, the data are a few measured isotherms per material, and the constraint is an inequality. In
predicting""")

E(r"""The reference model, P, is the cell
with hard constraints and van't Hoff terms: a positive mixture of Langmuir and cooperative terms written as the
derivative of one convex potential, fitted to each material.""",
r"""The reference model, P, is the cell
with hard constraints and van't Hoff terms: a positive mixture of Langmuir and cooperative terms written as the
derivative of one convex potential, fitted to each material. We call it machine-learned in a modest sense: it has
\V{p_npar}{18} parameters, fitted by gradient-based optimization to the isotherms of a single material, and it is much closer to a
classical mixture isotherm than to a network trained across many materials.""")

E(r"""\item A pre-registered, inconclusive accuracy comparison of the hard constraints with the penalty (error ratio
\V{h1b_R}{1.10}, \V{h1b_lo}{0.93} to \V{h1b_hi}{1.65}): no cost was detected, but a cost larger than the margin could
not be excluded.""",
r"""\item A pre-registered, inconclusive accuracy comparison of the hard constraints with the penalty (error ratio
\V{h1b_R}{1.10}, \V{h1b_lo}{0.93} to \V{h1b_hi}{1.65}): no cost was detected, but a cost larger than the margin could
not be excluded. The same holds against dual-site Sips (\V{h1e_R}{1.23}, \V{h1e_lo}{0.92} to \V{h1e_hi}{1.96}), a
classical model that carries the same guarantee.""")

# ---------------------------------------------------------------- discussion
E(r"""The problem is not peculiar to learned models: the isosteres of the
classical isostere extrapolation crossed in \V{iso_fold}{15} of \V{h3_fits}{26} extrapolations.""",
r"""The problem is not peculiar to learned models: the isosteres of the
classical isostere extrapolation crossed in \V{iso_fold}{15} of \V{h3_fits}{26} extrapolations.

Nor is the guarantee peculiar to them. The dual-site Sips model C1 is a sum of increasing terms, so it is monotone
without any added constraint. It had no violating fit, its accuracy could not be separated from P's
($R = \V{h1e_R}{1.23}$, \V{h1e_lo}{0.92} to \V{h1e_hi}{1.96}), and its heat left the range in \V{h3q_c1_any}{2} fits
against \V{h3q_p_any}{14} for P. For a single material with a few isotherms, these results therefore give no reason to
prefer P over C1. What P adds, a finite Henry slope and an isotherm derived from one potential, could not be tested on
these data. The choice between a hard constraint and a penalty arises only when the function class is wider than a sum of
increasing terms, as in a network, or in a mixture whose capacities may change sign, as in V-pen. Such flexible models are
used where one model must cover many materials or operating conditions, and there the guarantee has to be built in or
checked; whether our results carry over to that setting was not tested.""")

E(r"""A recent sorption model makes the opposite choice, keeping its thermodynamic constraints as penalties and
bringing the temperature dependence in through input features\cite{nooraiepour2026}. Here, P's""",
r"""A recent sorption model makes the opposite choice, keeping its thermodynamic constraints as penalties and
bringing the temperature dependence in through input features\cite{nooraiepour2026}, on the argument that a rigid van't
Hoff form may fail on heterogeneous surfaces\cite{nooraiepour2026arxiv}. Here, P's""")

E(r"""Most of its coefficients $\alpha_k$ sat at the bound zero (\V{ps_alpha0}{131} of
\V{ps_alpha_n}{156}).""",
r"""Most of its coefficients $\alpha_k$ sat at the bound zero (\V{ps_alpha0}{131} of
\V{ps_alpha_n}{156}). The argument for soft thermodynamic constraints is therefore not refuted here: fixing the signs
prevented an unphysical extrapolation on one material and made another worse.""")

E(r"""learned isotherm models fitted to so few temperatures should report
the spread over restarts, and water isotherms measured at four or more temperatures, with deposited numbers, may matter
more for temperature extrapolation than any constraint tested here.""",
r"""learned isotherm models fitted to so few temperatures should report
the spread over restarts. Water isotherms measured at four or more temperatures, with deposited numbers, would allow the
effect of the number of temperatures to be tested.""")

E(r"""and one chosen on tuning materials
that showed no violations did not transfer to new ones (post hoc).""",
r"""and one that showed no violations in the \V{vw_dev_fits}{8} extrapolations on the tuning materials still left some on new
ones (post hoc).""")

E(r"""\item Where a guarantee is wanted, build the property into the model; no accuracy cost was detected here, although one
of up to \V{h1b_cost_pct}{65}\% could not be excluded (pre-registered).""",
r"""\item Where a guarantee is wanted, first ask whether a classical model that has it, such as dual-site Sips, is enough. If
a more flexible model is needed, build the property in; no accuracy cost was detected here, although one of up to
\V{h1b_cost_pct}{65}\% could not be excluded (pre-registered).""")

# ---------------------------------------------------------------- conclusions
E(r"""model at its accuracy-tuned weight violated in \V{h3_vpen}{9} of \V{h3_fits}{26} (pre-registered).
\item The accuracy comparison""",
r"""model at its accuracy-tuned weight violated in \V{h3_vpen}{9} of \V{h3_fits}{26} (pre-registered).
\item A classical dual-site Sips model, monotone by construction as well, gave the same guarantee, and its accuracy could
not be separated from that of the constrained learned model ($R = \V{h1e_R}{1.23}$, \V{h1e_lo}{0.92} to
\V{h1e_hi}{1.96}; pre-registered). For one material with few isotherms, the guarantee alone is no reason to use a learned
model.
\item The accuracy comparison""")

E(r"""Beyond water sorbents, the study shows how to test a constraint strategy so that a null result can be
told apart from an inconclusive one, and it suggests that where a guarantee is wanted, building it into the model cost no detectable accuracy here, although a cost larger than
the margin was not excluded.""",
r"""Beyond water sorbents, the protocol fixes in advance what separates a null result from an inconclusive one; by
that standard, the primary comparison here was inconclusive, and a larger set of materials is needed to settle it.""")

# ---------------------------------------------------------------- use of AI tools: the model used for this revision
E(r"""Claude Code (models Claude Opus~\ID{5} and Claude Opus~\ID{5.5}) and Claude Science (model Claude""",
  r"""Claude Code (models Claude Opus~\ID{5}, Claude Opus~\ID{5.5} and Claude Opus~\ID{5.6}) and Claude Science (model Claude""")
E(r"""(Anthropic; models Claude Opus~\ID{5} and Claude Opus~\ID{5.5}) and Claude Science (Anthropic; model""",
  r"""(Anthropic; models Claude Opus~\ID{5}, Claude Opus~\ID{5.5} and Claude Opus~\ID{5.6}) and Claude Science (Anthropic; model""")


def ws(p):
    return re.compile(r"\s+".join(re.escape(w) for w in p.split()))


def main():
    path = os.path.join(SRC, "main_v2.tex")
    t = open(path, encoding="utf-8").read()
    bad = []
    a = re.compile(r"\\begin\{abstract\}.*?\\end\{abstract\}", re.S)
    if len(a.findall(t)) != 1:
        bad.append("abstract")
    t = a.sub(lambda m: ABSTRACT, t)
    for old, new in MAIN:
        n = len(ws(old).findall(t))
        if n != 1:
            bad.append(f"{n} matches: {old[:70]!r}")
            continue
        t = ws(old).sub(lambda m: new, t)
    if bad:
        print("NOT WRITTEN"); print("\n".join(bad)); return 1
    open(path, "w", encoding="utf-8", newline="\n").write(t)
    print("written,", len(MAIN) + 1, "edits")
    return 0


if __name__ == "__main__":
    sys.exit(main())
