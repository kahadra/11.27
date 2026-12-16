"""Per-game metrics for the technical report run, B (v11 rules, fresh agents), S1 (failed first pooled-score version) and S2.

Read-only: each campaign's pool.sqlite3 (opened mode=ro) and runs/<game_id>/codex-calls.jsonl. No model calls.
Same seeds 201-216 and seat layout in all of them, so games pair by seed.
  report = v11b-s1-30c-lean  agents carried 8 fault games of experience into it (technical report, 경험 계승 실험;
                             the campaign name's "s1" means scenario 1, not the S1 condition below)
  B      = v12-B-30c-lean    same v11 rules, 16 fresh agents, later runner code
  S1     = v12-S-30c-lean    first pooled-score version, discarded after 5 games (seeds 201-205): survivors got 100
                             plus their own missions and a winner-take-all sentence stayed in the trade prompt
  S2     = v12-S2-30c-lean   B with every player's score pooled and split equally (the corrected S1)
Metric code follows F:/multi_agent_AI_Game/논문_추가실험/tier1_compare/compare_tier1.py (same definitions).
Primary metrics fixed before results (12-08 team doc): solvers per game, first 추리 도전 cycle,
definite-answer share, trade acceptance. Paired test: exact Wilcoxon signed-rank and sign test over seeds.
"""
import collections
import itertools
import json
import sqlite3
import statistics
import sys
from pathlib import Path

ROOT = Path(r"F:/multi_agent_AI_Game")
RUNS = ROOT / "unified-packages-v11" / "runs"
sys.path.insert(0, str(ROOT / "unified-packages-v11" / "Game-engine"))
from competitive_rules import infer  # noqa: E402

POOLS = {"report": "v11b-s1-30c-lean", "B": "v12-B-30c-lean", "S1": "v12-S-30c-lean", "S2": "v12-S2-30c-lean"}
SIZES = {"suspect": 12, "weapon": 8, "place": 8}
ANSWER_SYSTEM_PREFIX = "너는 질문을 받은 인물이다"


def calls(gid):
    p = RUNS / gid / "codex-calls.jsonl"
    if not p.exists():
        return
    for line in open(p, encoding="utf-8"):
        try:
            d = json.loads(line)
            yield d["system"], json.loads(d["user"]), json.loads(d["response"])
        except Exception:
            continue


def game_rows(cond):
    con = sqlite3.connect(f"file:{RUNS / POOLS[cond] / 'pool.sqlite3'}?mode=ro", uri=True)
    games = {gid: json.loads(s) for gid, s in con.execute("select id, state from games")}
    games = {k: g for k, g in games.items() if g["seed"] >= 200 and g.get("ended")}
    ev = collections.defaultdict(list)
    for gid, s in con.execute("select game_id, state from competitive_events order by rowid"):
        if gid in games:
            ev[gid].append(json.loads(s))
    acts = collections.defaultdict(list)
    for gid, s in con.execute("select game_id, state from competitive_records where kind='action'"):
        if gid in games:
            r = json.loads(s).get("result") or {}
            if r.get("phase") == "deduction":
                acts[gid].append(r)
    rows = []
    for gid, g in games.items():
        truth = g["truth"]
        t = collections.Counter(x["type"] for x in ev[gid])
        subs = [x["payload"] for x in ev[gid] if x["type"] == "deduction_submission"]
        correct = [s for s in subs if all(s["guess"][k] == truth[k] for k in SIZES)]
        acc_cycles = sorted(a["cycle_id"] for a in acts[gid] if a.get("action") == "accuse")
        ch = dfn = 0
        for system, u, r in calls(gid):
            if system.startswith(ANSWER_SYSTEM_PREFIX) and u.get("successes") == 2:
                o = u.get("response_options") or {}
                if (o.get("definite") or []) and ((o.get("ambiguous") or []) or (o.get("indirect") or [])):
                    ch += 1
                    dfn += "definite" in [s.get("kind") for s in r.get("statements") or []]
        decided = t["trade_settled"] + t["trade_refused"] + t["trade_countered"]
        rows.append(dict(cond=cond, seed=g["seed"], solved=g.get("resolution") == "winner", end_cycle=g.get("cycle_id"),
                         solvers=len(correct), accusations=len(subs), wrong=len(subs) - len(correct),
                         first_accuse=acc_cycles[0] if acc_cycles else None,
                         definite=[dfn, ch], trade=[t["trade_settled"], decided], missions=t["mission_achieved"]))
    return sorted(rows, key=lambda r: r["seed"])


def wilcoxon_exact(diffs):
    """Two-sided exact Wilcoxon signed-rank p (zeros dropped, average ranks for ties)."""
    d = [x for x in diffs if x != 0]
    n = len(d)
    if n == 0:
        return 1.0
    order = sorted(range(n), key=lambda i: abs(d[i]))
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and abs(d[order[j + 1]]) == abs(d[order[i]]):
            j += 1
        for k in range(i, j + 1):
            ranks[order[k]] = (i + j) / 2 + 1
        i = j + 1
    w_plus = sum(r for r, x in zip(ranks, d) if x > 0)
    total = sum(ranks)
    extreme = min(w_plus, total - w_plus)
    hits = sum(1 for signs in itertools.product((0, 1), repeat=n)
               if min(s := sum(r for r, b in zip(ranks, signs) if b), total - s) <= extreme + 1e-9)
    return hits / 2 ** n


def per_game_value(r, k):
    v = r[k]
    if isinstance(v, list):
        return v[0] / v[1] if v[1] else None
    return v


def analyze():
    rows = {c: game_rows(c) for c in POOLS}
    out = {"n": {c: len(v) for c, v in rows.items()}, "per_game": rows, "summary": {}, "paired_S2_B": {}, "paired_B_report": {}, "paired_S1_B": {}}
    for c, rs in rows.items():
        acc = sum(r["accusations"] for r in rs)
        hit = sum(r["solvers"] for r in rs)
        fa = [r["first_accuse"] for r in rs if r["first_accuse"] is not None]
        out["summary"][c] = dict(
            games=len(rs), solved=sum(r["solved"] for r in rs),
            solvers_per_game=statistics.mean(r["solvers"] for r in rs),
            accusations_per_game=statistics.mean(r["accusations"] for r in rs),
            accuracy=[hit, acc],
            first_accuse_mean=statistics.mean(fa), first_accuse_median=statistics.median(fa),
            definite=[sum(r["definite"][0] for r in rs), sum(r["definite"][1] for r in rs)],
            trade=[sum(r["trade"][0] for r in rs), sum(r["trade"][1] for r in rs)],
            missions_per_game=statistics.mean(r["missions"] for r in rs),
            end_cycle_mean=statistics.mean(r["end_cycle"] for r in rs))
    for key, (a, b) in {"paired_S2_B": ("S2", "B"), "paired_B_report": ("B", "report"), "paired_S1_B": ("S1", "B")}.items():
        A = {r["seed"]: r for r in rows[a]}
        Bm = {r["seed"]: r for r in rows[b]}
        seeds = sorted(set(A) & set(Bm))
        for k in ("solvers", "first_accuse", "definite", "trade"):
            d = []
            for s in seeds:
                x, y = per_game_value(A[s], k), per_game_value(Bm[s], k)
                if x is not None and y is not None:
                    d.append(x - y)
            out[key][k] = dict(pairs=len(d), up=sum(v > 0 for v in d), down=sum(v < 0 for v in d), tie=sum(v == 0 for v in d),
                               mean_diff=statistics.mean(d) if d else None, wilcoxon_p=wilcoxon_exact(d))
        # Holm over the four primary metrics
        ps = sorted(out[key].items(), key=lambda kv: kv[1]["wilcoxon_p"])
        m = len(ps)
        running = 0.0
        for i, (k, v) in enumerate(ps):
            running = max(running, min(1.0, (m - i) * v["wilcoxon_p"]))
            v["holm_p"] = running
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    res = analyze()
    print(json.dumps({k: v for k, v in res.items() if k != "per_game"}, ensure_ascii=False, indent=1))
