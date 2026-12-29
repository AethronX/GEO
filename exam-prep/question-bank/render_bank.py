"""Renders questions.json into QUESTIONS.md (no answers) and ANSWERS.md, grouped by topic (course outline order)."""
import json, pathlib
here = pathlib.Path(__file__).parent
Q = [q for q in json.loads((here/"questions.json").read_text(encoding="utf-8")) if not q["dup_of"]]
order = [8,14,12,13,1,2,3,4,5,6,7,9,10]          # priority order
TYPE = {"mcq":"MCQ","multi":"Multi-select","tf":"True/False","fill":"Fill in the blank"}
L = "abcde"
qs = ["# Question Bank — practice questions (no answers)\n",
      "Sources: **A** = *Final exam Geology important questions* · **B** = *Geology MCQ Final Complete*. Both are practice collections, not dated past exams. Duplicates removed (originals kept in `questions.json`).\n",
      "Order = study priority: Topics 8, 14, 12, 13 first, then 1–5, then 6, 7, 9, 10. ⚠️ = source item corrupted/ambiguous (see answer notes).\n"]
an = ["# Answer Key & Explanations\n", "Confidence: high = textbook-standard · medium = wording ambiguity · low = corrupted/disputed source.\n"]
for t in order:
    items = [q for q in Q if q["topic"]==t]
    if not items: continue
    title = f"## Topic {t} — {items[0]['topic_title']} ({len(items)})\n"
    qs.append(title); an.append(title)
    for q in items:
        mark = " ⚠️" if q["conf"]!="high" or q["flags"] else ""
        qs.append(f"**{q['id']}** · {TYPE[q['type']]}{mark} — {q['q']}  ")
        for i,o in enumerate(q["options"]): qs.append(f"&nbsp;&nbsp;{L[i]}) {o}  ")
        if q["type"]=="tf": qs.append("&nbsp;&nbsp;( T / F )  ")
        qs.append("")
        ans = q["answer"]
        if q["type"]=="mcq": ans = f"{ans}) {q['options']['abcde'.index(ans)]}"
        line = f"**{q['id']}** → **{ans}**"
        if q["why"]: line += f" — {q['why']}"
        if q["trap"]: line += f" · *Trap:* {q['trap']}"
        if q["flags"]: line += f" · ⚠️ {q['flags']}"
        line += f" · _{q['src']} · conf: {q['conf']}_"
        an.append(line+"\n")
(here/"QUESTIONS.md").write_text("\n".join(qs), encoding="utf-8")
(here/"ANSWERS.md").write_text("\n".join(an), encoding="utf-8")
print("rendered", len(Q))
