"""Check our two fairness audits against the code of their authors (plans/confirmatory_plan.md, part N).

Usage:
    git clone https://github.com/jjcherian/fairaudit.git            (commit 3791fad)
    git clone https://github.com/bchugg/auditing-fairness.git       (commit 8b93bde)
    pip install statsmodels tqdm
    python extra/check_author_code.py FAIRAUDIT_DIR AUDITING_FAIRNESS_DIR
Our functions are read from the notebook, so exactly the code behind the paper is tested."""
import ast, json, os, sys
import numpy as np, pandas as pd
from scipy.stats import beta, norm

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])]
import methods as chugg
from fairaudit import Auditor, Metric

cells = json.load(open(os.path.join(ROOT, "LiPA_full_run.ipynb"), encoding="utf8"))["cells"]


def notebook_function(name):
    for c in cells:
        s = "".join(c["source"])
        if f"def {name}(" in s and s.startswith("%%step"):
            s = s.split("\n", 1)[1]
            for node in ast.parse(s).body:
                if isinstance(node, ast.FunctionDef) and node.name == name:
                    return ast.get_source_segment(s, node)


rng = np.random.default_rng(20261234)
CN = 2/(2 - np.log(3))
for f in ("cptab", "bet", "boot"):
    exec(notebook_function(f))

# 1. betting audit: wealth and stopping time on 200 random pairs of sequences
worst, steps, same = 0., 0, 0
for i in range(200):
    p, q = rng.uniform(.2, .9, 2)
    a, b = (rng.random(401) < p).astype(float), (rng.random(401) < q).astype(float)
    w = np.array(chugg.test_by_betting(a, b, alpha=.05)[0][1:])   # their loop starts at the second value and stops at rejection
    ours = np.exp(bet((a-b)[None, 1:]))[0]
    hit = np.flatnonzero(ours > 20)
    stop = hit[0]+1 if len(hit) else 400
    worst = max(worst, np.abs(ours[:len(w)]/w - 1).max())
    steps += len(w)
    same += stop == len(w)
print(f"betting audit: {steps} steps, largest relative difference of wealth {worst:.2e}, same stopping time in {same} of 200", flush=True)
pd.DataFrame([dict(sequences=200, steps=steps, max_relative_difference=worst, same_stopping_time=same)]).to_csv(os.path.join(ROOT, "results", "r3_betting_code_check.csv"), index=False)


# 2. bootstrap audit: package intervals on the same draws as LiPA and our version
def package(K, m, seed):
    G = len(K)
    Y = np.concatenate([np.r_[np.ones(k), np.zeros(m-k)] for k in K]).reshape(-1, 1)
    D = np.repeat(np.eye(G, dtype=bool), m, axis=0)
    au = Auditor(np.zeros_like(Y), Y, np.ones_like(Y), Metric("precision", lambda Z, Y: Y.astype(float).flatten(), lambda Z, Y, X=None: np.zeros_like(Y)))
    au.calibrate_groups(.05, "interval", D, bootstrap_params=dict(student="prob_bound", w_0=1e12, B=500, seed=seed))
    return np.array([np.ravel(au.query_group(g)[0][0]) for g in range(G)])


T = pd.read_csv(os.path.join(ROOT, "results", "r1_labelfree_all.csv"))
T = T[(T.thr == "rule") & (T.method == "source PPV")]
key = ["dataset", "target", "clf", "attr"]
main = T[T.attr.isin(["sex", "age", "marital"]) & ((T.dataset != "ACS income") | (T.attr == "sex"))]
sets = [("pair", g.truth.values) for _, g in main.groupby(key)] + [("race x sex", g.truth.values) for _, g in T[T.attr == "race x sex"].groupby(key)]
print(len(sets), "sets", pd.Series([s for s, _ in sets]).value_counts().to_dict(), flush=True)
rows = []
for n_set, (name, th) in enumerate(sets):
    for m in (50, 200):
        G = len(th)
        K = rng.binomial(m, th, (100, G))
        l, h = cptab(m, .05/G)
        Lb, Ub = boot(K, m)
        P = np.array([package(K[i], m, i) for i in range(100)])
        lo, hi = np.clip(P[..., 0], 0, 1), np.clip(P[..., 1], 0, 1)
        cov = lambda L, U: ((L <= th) & (th <= U)).all(1).mean()
        rows.append(dict(setting=name, groups=G, m=m, joint_lipa=cov(l[K], h[K]), joint_ours=cov(Lb, Ub), joint_package=cov(lo, hi),
                         width_lipa=(h-l)[K].mean(), width_ours=(Ub-Lb).mean(), width_package=(hi-lo).mean()))
    if n_set % 10 == 0:
        print("set", n_set, flush=True)
R = pd.DataFrame(rows)
R.to_csv(os.path.join(ROOT, "results", "r3_bootstrap_code_check.csv"), index=False)
print(R.groupby(["setting", "m"])[[c for c in R if c.startswith(("joint", "width"))]].mean().round(3).to_string())
