# JCIM submission sheet (copy-paste for the ACS Publishing Center)

Generated from the built manuscript (paper/tex/main.pdf) so that the form matches it. Check against the PDF before
pasting.

## Files to upload (in this order)
1. Manuscript: `paper/tex/main.pdf` (the LaTeX source `paper/tex/main.tex` with figures, if the system asks for source)
2. Supporting Information: `paper/tex/si.pdf`
3. TOC graphic: `paper/submission/toc_graphic.tif` (3.25 x 1.75 in, 600 dpi, RGB)
4. Cover letter: `paper/submission/cover_letter_jcim.pdf` (the live JCIM guidelines, read 2026-11-16: "A cover letter
   must accompany every manuscript submission"; it may be pasted in or attached). Optional extra:
   `paper/submission/jcim_checklist.pdf` (JCIM's older "Submission Cover Letter and Author Checklist" form, completed;
   source `jcim_checklist.md`), as a supplementary file only if the system offers a slot

## Form fields
- Journal: Journal of Chemical Information and Modeling
- Manuscript type: Article
- Title (12 words): Hard Constraints or Penalties? Temperature Extrapolation of MOF and COF Water Isotherms
- Authors, in this order: (1) Abdulhamid Batayhi, first author; (2) Hasan Cankurt, corresponding author. The
  corresponding author submits from his own ACS account, so that the ACS-ANKOS agreement can pay the open-access
  fee at acceptance.
- Author 2, Hasan Cankurt (corresponding author)
  - Affiliation: Department of Food Engineering, Faculty of Chemical and Metallurgical Engineering, Yildiz
    Technical University, 34220 Istanbul, Türkiye
  - E-mail: hasan.cankurt@yildiz.edu.tr
  - ORCID: 0009-0006-3269-5398 (linked in his ACS profile)
- Author 1, Abdulhamid Batayhi (first author)
  - Affiliation: Department of Mechatronics Engineering, Faculty of Mechanical Engineering, Yildiz Technical
    University, 34220 Istanbul, Türkiye
  - E-mail: abdulhamid.batayhi@std.yildiz.edu.tr (institutional address)
  - ORCID: 0009-0007-0374-6755 (link it in the ACS profile; JCIM asks that it not be typed into the manuscript)
- Keywords (only if the form asks; JCIM's ~8-10 keyword rule is stated for Perspectives and Reviews, and the
  manuscript has no keyword list): metal-organic frameworks; covalent organic frameworks; water adsorption;
  adsorption isotherm; isosteric heat; temperature extrapolation; neural networks; shape constraints;
  monotonicity; pre-registration
- Funding: none (this research received no specific funding)
- Competing interests: none
- Preprint: not posted on a preprint server, but the full text (main.pdf, si.pdf) is public in the code and data
  repository (github.com/abdulhamidbatayhi123/ai-isotherm-thermo) and its Zenodo archive (doi:10.5281/zenodo.24448979
  and later versions). If the form asks about prior posting, answer "yes" and give these two locations; the cover
  letter says the same.
- Previously submitted to JCIM: no
- Open access: at submission choose no paid option. At acceptance choose open access with a CC BY license under
  the ACS-ANKOS read-and-publish agreement (Yildiz Teknik Universitesi participates; 100% of the APC in ACS hybrid
  journals; the submitting corresponding author must be affiliated; eligibility and the YTU quota are checked at
  acceptance, so ask the YTU library about the quota then).
- Do NOT request immediate posting of the accepted manuscript (that triggers ACS's article development charge).
- Suggested reviewers: optional (see `paper/submission/suggested_reviewers.md` if present)
- Generative AI: disclosed in the Acknowledgment (Claude Opus 5 and Opus 5.5, Anthropic, through Claude Code and Claude Science; drafting
  and language editing, code, bibliographic checks; the first author designed the study and made every decision; both authors take responsibility)

## Abstract (200 words, 4 sentences, as rendered)
Learned models of water isotherms in metal-organic and covalent organic frameworks (MOFs and COFs) can predict uptake that falls as pressure rises, and monotonicity can be built into the model or added as a training penalty. In a pre-registered benchmark on 13 frameworks, a potential-based model (P), monotone with a finite Henry slope by construction, was compared with a penalty-trained relaxation of it, neural networks and classical models in predicting the isotherm at the highest or lowest measured temperature, 5 to 25 K beyond the nearest training temperature. None of the four accuracy comparisons separated P from its comparator (against the penalty model, error ratio 1.10, 95% confidence interval 0.93 to 1.65; non-inferiority within 25% not established), characteristic-curve models had the lowest median errors (descriptive), and the penalty model predicted falling or negative uptake in 9 of 26 extrapolations at its accuracy-tuned weight and in 4 at a post hoc weight chosen on development materials. P’s shape constraints guarantee monotone isotherms without tuning a weight, but not heats of physical sign: its isosteric heat left the range 0 to 150 kJ mol⁻¹ in 14 extrapolations, 10 with negative values (post hoc), so the temperature dependence needs constraints of its own.

## Data and software availability
Code, run records, results, pre-registration and freeze manifest: https://github.com/abdulhamidbatayhi123/ai-isotherm-thermo,
archived at https://doi.org/10.5281/zenodo.24448979 (v1.1.7). Isotherm point lists: 6 confirmatory and 1 development
materials with CC BY 4.0 sources are public in data/open; 6 confirmatory and 3 development materials are extracted by
the repository's scripts from free sources (NIST/ARPA-E database, open-access source data and supporting information);
COF-432 comes from a subscription article (list available to the editor and reviewers in confidence).
