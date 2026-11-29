"""Gate for the Digital Discovery v2 sources of Paper 3A (presentation rewrite of the frozen v1.1.7 study).

Runs the repository's own number gate (paper/tex/build_ms.py, G1) on main_v2.tex + esi_v2.tex with the v1.1.7
bindings plus the presentation-only additions of tools/bindings_v2_delta.py, evaluated against the result files of
the repository checkout given (must be v1.1.7 = c5ce7e2). Also: G3 paragraphs, G4 banned phrases, G2 static
references (cite keys, labels, Supplementary Notes), cross-references to ESI tables/figures/notes, and a comparison
of every bound value with v1.1.7.

    python tools/gate_v2.py <repo root at c5ce7e2>
Exit 1 on any failure. Writes tools/gate_v2_report.txt and tools/bindings_v2_merged.json.
"""
import json, os, re, subprocess, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
REPO = os.path.abspath(sys.argv[1])
TEX117 = os.path.join(REPO, "paper", "tex")
sys.path.insert(0, TEX117)
import build_ms as bm  # noqa: E402
bm.ROOT = REPO
sys.path.insert(0, HERE)
import bindings_v2_delta as delta  # noqa: E402

out = []
def say(s=""):
    print(s); out.append(s)

head = subprocess.run(["git", "-C", REPO, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
say(f"repository HEAD {head}")
_d = subprocess.run(["git", "-C", REPO, "diff", "--quiet", "c5ce7e2", "--", "results", "data", "src", "scripts",
                    "PREREG_P3A.md", "paper/tex/bindings.json", "paper/tex/build_ms.py", "paper/tex/main.tex",
                    "paper/tex/si.tex", ":!scripts/zenodo_draft_p3a.py"]).returncode  # the Zenodo metadata script is not an input
say(f"inputs identical to v1.1.7 (c5ce7e2): {_d == 0}")
if _d != 0:
    say("FAIL: results/data/code/v1.1.7 sources differ from c5ce7e2"); sys.exit(1)

B117 = json.load(open(os.path.join(TEX117, "bindings.json"), encoding="utf-8"))
B = {"about": B117["about"], "files": dict(B117["files"]), "bindings": dict(B117["bindings"])}
B["files"].update(delta.FILES)
clash = [k for k in delta.ADD if k in B117["bindings"]]
B["bindings"].update(delta.ADD)
for k in delta.REMOVE:
    B["bindings"].pop(k, None)
json.dump(B, open(os.path.join(HERE, "bindings_v2_merged.json"), "w", encoding="utf-8"), indent=1)
say(f"bindings: v1.1.7 {len(B117['bindings'])}, added {len(delta.ADD)}, removed (no longer used) {len(delta.REMOVE)}, "
    f"redefined existing keys {len(clash)} {clash}")

def read(p):
    return open(p, encoding="utf-8").read()

texts = {"main.tex": read(os.path.join(SRC, "main_v2.tex")), "si.tex": read(os.path.join(SRC, "esi_v2.tex"))}
fails, report = [], {}
bm.gate_numbers(texts, B, fails, report)
bm.gate_paragraphs(texts, fails, report)
bm.gate_banned(texts, fails, report)
master = json.load(open(os.path.join(HERE, "refs_master_v2.json"), encoding="utf-8")) if os.path.exists(
    os.path.join(HERE, "refs_master_v2.json")) else None
if master is None:
    sys.path.insert(0, HERE)
    import refs_v2  # noqa: E402
    master = refs_v2.master(REPO)
bm.gate_refs_static(texts, master, fails, report)
# build_ms G2 recognises 'Supplementary Fig. Sn' / 'Figure Sn' only; RSC style writes 'Fig.~Sn' (checked below)
alltxt = texts["main.tex"] + texts["si.tex"]
fails[:] = [f for f in fails if not (re.match(r"G2: Supplementary Fig\. S(\d+) is never cited", f) and
            re.search(r"Figs?\.~S" + re.match(r"G2: Supplementary Fig\. S(\d+)", f).group(1) + r"\b", alltxt))]
say(f"G1 bound-number uses {report['G1_n_uses']} over {report['G1_n_keys']} keys; unbound tokens main "
    f"{report['G1_main.tex_unbound']}, ESI {report['G1_si.tex_unbound']}")

# --- every bound value against v1.1.7: a key used with a value that v1.1.7 never wrote for it is a changed number
def vals(tex):
    d = defaultdict(set)
    body = bm.strip_comments(bm.body_of(tex))
    for name in ("V", "W"):
        for _, _, (k, lit) in bm.macro_uses(body, name, 2):
            d[k].add(lit.replace(" ", ""))
    return d
old = defaultdict(set)
for f in ("main.tex", "si.tex"):
    for k, v in vals(read(os.path.join(TEX117, f))).items():
        old[k] |= v
new = defaultdict(set)
for t in texts.values():
    for k, v in vals(t).items():
        new[k] |= v
changed = {k: (sorted(old[k]), sorted(new[k] - old[k])) for k in new if k in old and new[k] - old[k]}
added = sorted(k for k in new if k not in old)
dropped = sorted(k for k in old if k not in new)
say(f"keys used in v2 {len(new)}; also in v1.1.7 {len(new) - len(added)}; new presentation keys {len(added)}; "
    f"v1.1.7 keys no longer used {len(dropped)}")
say(f"CHANGED BOUND NUMBERS (key reused with a value v1.1.7 never wrote): {len(changed)}")
for k, (a, b) in changed.items():
    say(f"   {k}: v1.1.7 {a} -> v2 also {b}")
    fails.append(f"changed bound number {k}")
for k in added:
    bnd = B["bindings"].get(k, {})
    say(f"   new key {k} = {sorted(new[k])}  <- {bnd.get('expr') or bnd.get('doc')}")
say("   v1.1.7 keys not used in v2: " + ", ".join(dropped))
for k in dropped:
    if k in B["bindings"]:
        fails.append(f"key {k} dropped from text but still in bindings (list it in REMOVE)")

# --- ESI cross-references from the main text
esi = texts["si.tex"]
tabs = set(re.findall(r"Table~S(\d+):", esi)); figs = set(re.findall(r"Fig\.~S(\d+):", esi))
notes = set(re.findall(r"Note~S\\snote\{(\d+)\}:", esi))
for doc in ("main.tex", "si.tex"):
    body = bm.strip_comments(bm.body_of(texts[doc]))
    for n in re.findall(r"Tables?~S(\d+)", body):
        if n not in tabs: fails.append(f"{doc}: Table S{n} not in ESI")
    for n in re.findall(r"Figs?\.~S(\d+)", body):
        if n not in figs: fails.append(f"{doc}: Fig. S{n} not in ESI")
    for n in re.findall(r"S\\snote\{(\d+)\}", body):
        if n not in notes: fails.append(f"{doc}: Note S{n} not in ESI")
say(f"ESI defines Tables S{sorted(map(int,tabs))}, Figs S{sorted(map(int,figs))}, Notes S{sorted(map(int,notes))}")
mb = bm.strip_comments(bm.body_of(texts["main.tex"]))
abst = bm.section_text(mb, re.escape("\\begin{abstract}"), re.escape("\\end{abstract}"))
aw = bm.rendered_words(abst)
say(f"abstract words (build counter) {aw}")
if aw > 250: fails.append(f"abstract {aw} > 250 words")
if "Here we" not in abst: fails.append("abstract has no 'Here we' sentence")

say(""); say(f"FAILURES {len(fails)}")
for f in fails: say("  " + f)
open(os.path.join(HERE, "gate_v2_report.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
sys.exit(1 if fails else 0)
