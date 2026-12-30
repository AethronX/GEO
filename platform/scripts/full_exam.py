"""Builds MOCK_EXAM_03 (full, all topics, all 7 types, topic-tagged) as print HTML + key.
Practice exam: styled after the supplied practice collections; NOT a prediction of the real paper."""
import json, random, html, collections, pathlib
random.seed(2027)
Q = [q for q in json.load(open('content/questions.json')) if q['review_status'] == 'ok' and not q.get('dup_of')]
D = json.load(open('/tmp/claude-0/s/547151505246/scratchpad/diag.json'))
PRI = {8: 3, 14: 3, 12: 3, 13: 3, 1: 2, 2: 2, 3: 2, 4: 2, 5: 2, 6: 1, 7: 1, 9: 1, 10: 1}
TOP = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14]
e = html.escape
def take(typ, n, src_first=True):
    pool = [q for q in Q if q['type'] == typ]; random.shuffle(pool)
    if src_first: pool.sort(key=lambda q: (q['origin'] != 'source', q['difficulty'] < 2))
    out, fam, per = [], set(), collections.Counter()
    for rnd in range(1, 6):          # round-robin by topic, weighted by priority
        for t in sorted(TOP, key=lambda t: -PRI[t]):
            if per[t] >= PRI[t] * rnd: continue
            for q in pool:
                if len(out) >= n: break
                if q['topic'] == t and q['family'] not in fam and q not in out:
                    out.append(q); fam.add(q['family']); per[t] += 1; break
        if len(out) >= n: break
    random.shuffle(out); return out
mcq, tf, fill = take('mcq', 45), take('tf', 30), take('fill', 20)
match = [q for q in Q if q['type'] == 'match' and q['id'] in ('G-08-M1', 'G-14-M1', 'G-12-M1', 'G-13-M1', 'G-02-M1')]
label = [q for q in Q if q['type'] == 'label']
draw = [q for q in Q if q['type'] == 'draw' and q['id'] in ('G-08-D1', 'G-12-D1', 'G-13-D1', 'G-14-D1', 'G-04-D1')]
short = [q for q in Q if q['type'] == 'short' and q['id'] in ('G-08-S1', 'G-14-S1', 'G-13-S1', 'G-12-S1', 'G-05-S1', 'G-02-S1', 'G-04-S1', 'G-03-S1', 'G-01-S1')]
tag = lambda q: f'<span class="t">T{q["topic"]}</span>'
P, K = [], []; n = 0
def sec(title, marks, note=''): P.append(f'<h2>{title} <small>({marks} marks)</small></h2>' + (f'<p class="note">{note}</p>' if note else ''))
sec('Section A — Multiple Choice', len(mcq), 'Choose the ONE best answer.')
for q in mcq:
    n += 1; ans = 'abcd'[min(3, 'abcde'.index(q['answer'][0]))] if q['answer'] else '?'
    P.append(f'<div class="q">{tag(q)}<b>{n}.</b> {e(q["q"])}<ol type="a">' + ''.join(f'<li>{e(o)}</li>' for o in q['options']) + '</ol></div>')
    K.append((n, q, f'({q["answer"]}) {e(q["options"]["abcde".index(q["answer"][0])])}'))
sec('Section B — True / False', len(tf) * 2, 'Write T or F. If FALSE, correct the statement (1 mark T/F + 1 mark correction).')
for q in tf:
    n += 1; P.append(f'<div class="q">{tag(q)}<b>{n}.</b> {e(q["q"])} <span class="blank">(&nbsp;&nbsp;&nbsp;)</span></div>')
    K.append((n, q, ('TRUE' if q['answer'].upper().startswith('T') else 'FALSE') + (f' — {e(q["why"])}' if q.get('why') else '')))
sec('Section C — Fill in the Blanks', len(fill))
for q in fill:
    n += 1; P.append(f'<div class="q">{tag(q)}<b>{n}.</b> {e(q["q"]).replace("______", "<u>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</u>")}</div>'); K.append((n, q, e(q['answer'])))
sec('Section D — Matching', sum(len(q['pairs']) for q in match), 'Write the letter of the matching description. One mark each.')
for q in match:
    n += 1; R = [p[1] for p in q['pairs']]; random.shuffle(R)
    P.append(f'<div class="q keep">{tag(q)}<b>{n}.</b> {e(q["q"])}<table class="m"><tr><td>' + ''.join(f'<div>{i+1}. {e(p[0])} &nbsp;____</div>' for i, p in enumerate(q['pairs'])) + '</td><td>' + ''.join(f'<div>{"ABCDEFG"[i]}. {e(r)}</div>' for i, r in enumerate(R)) + '</td></tr></table></div>')
    K.append((n, q, ' · '.join(f'{i+1}→{"ABCDEFG"[R.index(p[1])]}' for i, p in enumerate(q['pairs']))))
sec('Section E — Labelling', sum(len(q['markers']) for q in label), 'Write the name of each numbered part.')
for q in label:
    n += 1; P.append(f'<div class="q keep">{tag(q)}<b>{n}.</b> {e(q["q"])}<div class="d">{D[q["diagram"]]}</div>' + ''.join(f'<div>{i+1}. ______________________</div>' for i in range(len(q['markers']))) + '</div>')
    K.append((n, q, ' · '.join(f'{i+1}={e(m)}' for i, m in enumerate(q['markers']))))
sec('Section F — Sketching', len(draw) * 4, 'Draw neat, LABELLED sketches. Marks are for labels and correct relationships, not art.')
for q in draw:
    n += 1; P.append(f'<div class="q keep">{tag(q)}<b>{n}.</b> {e(q["q"])}<div class="box"></div></div>'); K.append((n, q, 'Marking: ' + ' | '.join(e(r) for r in q['rubric'])))
sec('Section G — Short Answers', len(short) * 4, 'Answer in 3–5 lines. Use the correct scientific terms.')
for q in short:
    n += 1; P.append(f'<div class="q keep">{tag(q)}<b>{n}.</b> {e(q["q"])}<div class="lines"></div></div>'); K.append((n, q, e(q['answer']) + '<br><i>Marking: ' + ' | '.join(e(r) for r in q['rubric']) + '</i>'))
total = len(mcq) + len(tf) * 2 + len(fill) + sum(len(q['pairs']) for q in match) + sum(len(q['markers']) for q in label) + len(draw) * 4 + len(short) * 4
cov = collections.Counter(q['topic'] for _, q, _ in K)
CSS = '''@page{size:A4;margin:16mm 15mm}body{font:11pt/1.45 Inter,Arial,sans-serif;color:#14201f}h1{font-size:20pt;margin:0;color:#0f5c5c}h2{font-size:13pt;background:#0f5c5c;color:#fff;padding:5px 10px;border-radius:6px;margin:18px 0 8px;break-after:avoid}h2 small{font-weight:400;opacity:.85}
.note{margin:0 0 8px;color:#5d6b69;font-style:italic}.q{margin:0 0 9px;break-inside:avoid}.keep{break-inside:avoid}.q ol{margin:3px 0 0;padding-left:26px}.q li{margin:1px 0}
.t{display:inline-block;background:#dcecea;color:#0f5c5c;font-weight:700;font-size:8.5pt;border-radius:9px;padding:0 7px;margin-right:6px}
.m{width:100%;border-collapse:collapse;margin-top:4px}.m td{vertical-align:top;width:50%;padding:4px 8px;border:1px solid #e3e1da}.d svg{width:360px;display:block;margin:6px auto}
.box{height:200px;border:1.5px dashed #9fb0ad;border-radius:8px;margin-top:6px}.lines{height:95px;background:repeating-linear-gradient(#fff 0 22px,#cfd6d4 22px 23px);margin-top:4px}
.hd{display:flex;justify-content:space-between;border-bottom:2px solid #0f5c5c;padding-bottom:8px;margin-bottom:6px}.disc{background:#fdf1db;color:#7a4d00;padding:8px 10px;border-radius:6px;font-size:9.5pt}
.k{margin:0 0 6px;break-inside:avoid;font-size:10pt}.k .w{color:#5d6b69;font-size:9pt}.k .tr{color:#b06d00;font-size:9pt}'''
head = f'''<div class="hd"><div><h1>ERSC 2101 — Comprehensive Mock Final (Mock 03)</h1>Introduction to Geology I · Sultan Qaboos University</div><div style="text-align:right">Total: <b>{total} marks</b><br>{n} questions · Suggested time: 2 h 30 min<br>Name: ____________________</div></div>
<p class="disc">Practice exam built from the course practice collections and the study guide. It is longer than the real paper on purpose. It is <b>not</b> a prediction of the actual exam. Each question shows its topic number (e.g. <b>T8</b>). Topics: ''' + ' · '.join(f'T{t}:{cov[t]}' for t in TOP) + '</p>'
pathlib.Path('/home/user/GEO/exam-prep/mock-exams/MOCK_EXAM_03.html').write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Mock 03</title><style>{CSS}</style></head><body>{head}{"".join(P)}</body></html>')
KK = ''.join(f'<div class="k"><span class="t">T{q["topic"]}</span><b>{i}.</b> {a}' + (f'<div class="tr">⚠ Trap: {e(q["trap"])}</div>' if q.get('trap') else '') + (f'<div class="w">{e(q["why"])}</div>' if q.get('why') and q['type'] in ('mcq', 'fill') else '') + f'<div class="w">Source: {"practice collection" if q["origin"] == "source" else "generated from study guide"} · {q["id"]}</div></div>' for i, q, a in K)
pathlib.Path('/home/user/GEO/exam-prep/mock-exams/MOCK_EXAM_03_KEY.html').write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Mock 03 Key</title><style>{CSS}</style></head><body><h1>Mock 03 — Answer Key & Marking Scheme</h1><p class="disc">Total {total} marks. Grade bands for self-check: ≥90% A range. Review every wrong answer by topic tag.</p>{KK}</body></html>')
print(n, total, dict(cov), collections.Counter(q['origin'] for _, q, _ in K))
