#!/usr/bin/env python3
"""Geology Intelligence — adaptive practice (transparent Leitner spaced repetition).

Usage:
  python3 adaptive-engine/quiz.py                 # 15 due questions, priority topics first
  python3 adaptive-engine/quiz.py -n 30 -t 8 14   # 30 questions from topics 8 and 14
  python3 adaptive-engine/quiz.py --stats         # mastery per topic + error categories

Scheduling (simple and explainable, see docs/DATA_MODEL.md):
  Box 1 → due now · Box 2 → +1 day · Box 3 → +2 days · Box 4 → +4 days · Box 5 (mastered) → +8 days
  Correct & confident → up one box. Correct but unsure → stay. Wrong → back to Box 1.
  Selection: due items first, weakest boxes first, then never-seen items; topics weighted by priority.
Data: student-profile/attempts.jsonl (append-only log) and student-profile/state.json (boxes).
"""
import argparse, json, random, time, datetime, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
BANK = ROOT / "exam-prep/question-bank/questions.json"
PROF = ROOT / "student-profile"; PROF.mkdir(exist_ok=True)
LOG, STATE = PROF / "attempts.jsonl", PROF / "state.json"
INTERVAL_DAYS = {1: 0, 2: 1, 3: 2, 4: 4, 5: 8}
PRIORITY = {8: 3, 14: 3, 12: 3, 13: 3, 1: 2, 2: 2, 3: 2, 4: 2, 5: 2, 6: 1, 7: 1, 9: 1, 10: 1}
ERRORS = {"1": "knowledge_gap", "2": "misunderstanding", "3": "concept_confusion", "4": "misread_question",
          "5": "careless", "6": "diagram_interpretation", "7": "weak_memorization", "8": "uncertain"}

def inp(prompt):
    try: return input(prompt)
    except EOFError: raise SystemExit("\nInput ended — progress up to the last answered question is saved.")

def load_state():
    return json.loads(STATE.read_text()) if STATE.exists() else {}

def due(st, qid, now):
    s = st.get(qid)
    return s is None or s["next_due"] <= now

def pick(bank, st, n, topics):
    now = time.time()
    pool = [q for q in bank if not q["dup_of"] and (not topics or q["topic"] in topics) and due(st, q["id"], now)]
    def score(q):
        s = st.get(q["id"]); box = s["box"] if s else 2.5      # unseen sits between box 2 and 3
        return (box, -PRIORITY.get(q["topic"], 1), random.random())
    pool.sort(key=score)
    return pool[:n]

def check(q, given):
    g = given.strip().lower(); a = q["answer"].strip().lower()
    if q["type"] in ("mcq", "tf"): return g[:1] == a[:1]
    if q["type"] == "multi": return sorted(g.replace(" ", "").split(",")) == sorted(a.replace(" ", "").split(","))
    return None                                              # fill-in: self-graded

def ask(q):
    print(f"\n[{q['id']}] Topic {q['topic']} · {q['type'].upper()}\n{q['q']}")
    for i, o in enumerate(q["options"]): print(f"   {'abcde'[i]}) {o}")
    if q["type"] == "tf": print("   (T / F)")
    t0 = time.time(); given = inp("> ")
    spent = round(time.time() - t0, 1)
    ok = check(q, given)
    print(f"   Answer: {q['answer']}" + (f" — {q['why']}" if q["why"] else ""))
    if q["trap"]: print(f"   Trap: {q['trap']}")
    if ok is None: ok = inp("   Were you right? (y/n) ").lower().startswith("y")
    conf = inp("   Confidence 1 (guess) – 3 (sure): ").strip() or "2"
    err = None
    if not ok:
        print("   Why wrong? " + " · ".join(f"{k}={v}" for k, v in ERRORS.items()))
        err = ERRORS.get(inp("   > ").strip(), "unclassified")
    return dict(qid=q["id"], ts=datetime.datetime.now().isoformat(timespec="seconds"), given=given,
                correct_answer=q["answer"], correct=ok, seconds=spent, confidence=int(conf) if conf.isdigit() else 2,
                error=err, topic=q["topic"], difficulty=q["difficulty"])

def update(st, a):
    s = st.get(a["qid"], {"box": 1, "seen": 0, "wrong": 0})
    s["seen"] += 1
    if not a["correct"]: s["box"] = 1; s["wrong"] += 1
    elif a["confidence"] >= 3: s["box"] = min(5, s["box"] + 1)
    s["next_due"] = time.time() + INTERVAL_DAYS[s["box"]] * 86400
    st[a["qid"]] = s

def stats(bank):
    st = load_state(); att = [json.loads(l) for l in LOG.read_text().splitlines()] if LOG.exists() else []
    by = collections.defaultdict(lambda: [0, 0, 0])
    uniq = [q for q in bank if not q["dup_of"]]
    for q in uniq:
        b = by[q["topic"]]; b[0] += 1
        if st.get(q["id"], {}).get("box", 0) >= 4: b[1] += 1
    for a in att: by[a["topic"]][2] += 0 if a["correct"] else 1
    print("Topic | questions | mastered (box≥4) | total errors")
    for t in sorted(by): print(f"{t:>5} | {by[t][0]:>9} | {by[t][1]:>16} | {by[t][2]:>12}")
    errs = collections.Counter(a["error"] for a in att if a["error"])
    print("\nError categories:", dict(errs) or "none yet")
    acc = sum(a["correct"] for a in att) / len(att) if att else 0
    print(f"Attempts: {len(att)} · accuracy {acc:.0%}")

def main():
    p = argparse.ArgumentParser(); p.add_argument("-n", type=int, default=15)
    p.add_argument("-t", type=int, nargs="*"); p.add_argument("--stats", action="store_true")
    a = p.parse_args(); bank = json.loads(BANK.read_text(encoding="utf-8"))
    if a.stats: return stats(bank)
    st = load_state(); qs = pick(bank, st, a.n, a.t)
    if not qs: return print("Nothing due. Come back later or use -t to drill a topic.")
    right = 0
    for q in qs:
        att = ask(q); right += att["correct"]; update(st, att)
        with LOG.open("a") as f: f.write(json.dumps(att, ensure_ascii=False) + "\n")
        STATE.write_text(json.dumps(st, indent=1))
    print(f"\nSession: {right}/{len(qs)} correct. Progress saved in student-profile/. Commit it to back it up.")

if __name__ == "__main__":
    main()
