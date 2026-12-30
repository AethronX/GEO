"""Builds MOCK_EXAM_03 (full, all topics, all 7 types, topic-tagged) as print HTML + key.
Practice exam: styled after the supplied practice collections; NOT a prediction of the real paper."""
import json, random, html, collections, pathlib, re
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
for _l in (mcq, tf, fill, match, label, draw, short): _l.sort(key=lambda q: q['topic'])   # group each section by topic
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

# Section H — Dr. Amani style: items from the real Quiz 1 (Spring 2025) and her Chapter 1 notes (Drive folder ERSC22101)
H = [
 ('mcq',2,'Alternating positive and negative magnetic anomalies in the oceanic crust form a stripe-like pattern parallel to',['the equator','lines of longitude','continental margins','mid-oceanic ridges','all the above answers are correct'],'d','Seafloor spreading records reversals symmetrically on both sides of the ridge.','"All the above" is a distractor she uses.','quiz'),
 ('tf',1,'The geosphere, hydrosphere, and atmosphere are the only spheres that are interacting with each other, and that interaction has resulted in the biosphere.',None,'F','All FOUR spheres (incl. biosphere) interact; the biosphere is one of the spheres, not a product.','Trap word: "only".','quiz'),
 ('tf',1,"Time scales for Earth's processes range from milliseconds to only a few millions of years.",None,'F','They range from milliseconds to BILLIONS of years.','Trap word: "only a few millions".','quiz'),
 ('tf',3,'The continental crust is thicker and less dense than the oceanic crust.',None,'T','Continental up to ~70 km, granodiorite; oceanic 3–15 km, basalt.','Easy to flip "less dense" ↔ "denser".','quiz'),
 ('tf',1,'The catastrophism theory describes the origin of the solar system from the merging of a rotating cloud of interstellar dust and gas.',None,'F','That is the Nebular Hypothesis. Catastrophism (Ussher) = landforms formed by sudden catastrophes.','She swaps theory names.','quiz'),
 ('mcq',1,'The process by which an originally homogeneous Earth developed a dense core and a light crust is called',['accretion','metamorphism','differentiation','compression'],'c','Density separation: iron/nickel sank, lighter silicates rose.','Accretion = growth by collisions, not layering.','quiz'),
 ('mcq',1,'Outer planets are',['made of heavy materials','non of above','have no moons and rings','made of lighter gaseous materials'],'d','Jovian planets: H and He, large, many moons and rings.','','quiz'),
 ('mcq',1,'The ______ refers to the sum total of all life on Earth.',['Atmosphere','Lithosphere','Biosphere','Hydrosphere'],'c','','','quiz'),
 ('tf',1,'Earth is one of the gas giant planets.',None,'F','Earth is a terrestrial (inner, rocky) planet.','','quiz'),
 ('tf',1,'Scientists believe that oxygen existed before the formation of the Earth.',None,'T','Official quiz key: True (elements existed in the nebula).','Counter-intuitive — she marked it TRUE.','quiz'),
 ('tf',1,'Most researchers conclude that Earth and the other planets formed at essentially the same time.',None,'T','Nebular hypothesis: planets formed together from the same nebula.','','quiz'),
 ('tf',3,'The mantle is completely solid and cannot move.',None,'F','Mostly solid but behaves like a semi-liquid (plastic) in parts due to high T and P, allowing slow flow.','Dr. Amani note #3.','notes'),
 ('mcq',2,'What powers the movement of tectonic plates?',['The Moon\'s gravity','Convection currents in the mantle','Ocean currents','Earth\'s magnetic field'],'b','Heat drives mantle convection which pushes the plates.','','notes'),
 ('mcq',1,'The source of the heat that moves Earth\'s crust is',['solar radiation only','residual heat from Earth\'s formation and radioactive decay','friction of ocean tides','burning of fossil fuels'],'b','','','notes'),
 ('mcq',1,'Why are the outer planets bigger in size?',['They are closer to the Sun','They accumulated more hydrogen and helium in the cold outer solar system','They are made of iron','They formed earlier than the inner planets'],'b','','','notes'),
 ('tf',1,"The hydrogen and helium of the nebula were trapped by Earth's gravity and form most of the atmosphere today.",None,'F','They escaped to space; too light to be held by Earth\'s gravity.','Dr. Amani note #12.','notes'),
 ('tf',5,"Secondary (S) waves pass through Earth's outer core.",None,'F','S-waves cannot travel through liquid → evidence the outer core is liquid.','Dr. Amani note #16.','notes'),
 ('fill',1,'Earth was not formed as one single layer because heavier elements such as iron and nickel ______ while lighter elements rose.',None,'sank','Differentiation (fractionation).','','notes'),
 ('tf',3,'The lithosphere includes the crust and the upper mantle, but not the core.',None,'T','Note #11: lithosphere = crust + uppermost mantle.','','notes'),
 ('tf',1,"Meteorites are believed to have a composition similar to Earth's core.",None,'T','Note #14: formed from the same primordial material.','','notes'),
 ('fill',1,'Scientists know Earth has internal layers by studying ______ from earthquakes.',None,'seismic waves','They change speed/direction at layer boundaries.','','notes'),
]
H.sort(key=lambda h: h[1])
sec('Section H — Dr. Amani Style (real Quiz 1 Sp25 + her Chapter 1 notes)', sum(2 if h[0]=='tf' else 1 for h in H), 'T/F: if FALSE, correct it. ★ = item from the real Spring 2025 quiz.')
for typ, t, qq, opts, ans, why, trap, srcx in H:
    n += 1; q = {'topic': t, 'type': typ, 'q': qq, 'options': opts or [], 'answer': ans, 'why': why, 'trap': trap, 'origin': 'source' if srcx == 'quiz' else 'generated', 'id': ('Quiz1-Sp25' if srcx == 'quiz' else 'DrAmani-Notes-Ch1')}
    star = '★ ' if srcx == 'quiz' else ''
    if typ == 'mcq':
        P.append(f'<div class="q">{tag(q)}<b>{n}.</b> {star}{e(qq)}<ol type="a">' + ''.join(f'<li>{e(o)}</li>' for o in opts) + '</ol></div>'); K.append((n, q, f'({ans}) {e(opts["abcde".index(ans)])} — {e(why)}'))
    elif typ == 'tf':
        P.append(f'<div class="q">{tag(q)}<b>{n}.</b> {star}{e(qq)} <span class="blank">(&nbsp;&nbsp;&nbsp;)</span></div>'); K.append((n, q, ('TRUE' if ans == 'T' else 'FALSE') + f' — {e(why)}'))
    else:
        P.append(f'<div class="q">{tag(q)}<b>{n}.</b> {e(qq).replace("______", "<u>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</u>")}</div>'); K.append((n, q, e(ans) + f' — {e(why)}'))
HM = sum(2 if h[0]=='tf' else 1 for h in H)
TN = {t['n']: t['en'] for t in json.load(open('content/topics.json'))}
_P, _cur = [], None
for _x in P:
    if _x.startswith('<h2>'): _cur = None
    else:
        _m = re.search(r'<span class="t">T(\d+)</span>', _x)
        if _m and int(_m.group(1)) != _cur:
            _cur = int(_m.group(1)); _P.append(f'<div class="tdiv">T{_cur} — {e(TN[_cur])}</div>')
    _P.append(_x)
P = _P

total = HM + len(mcq) + len(tf) * 2 + len(fill) + sum(len(q['pairs']) for q in match) + sum(len(q['markers']) for q in label) + len(draw) * 4 + len(short) * 4
cov = collections.Counter(q['topic'] for _, q, _ in K)
CSS = '''@page{size:A4;margin:16mm 15mm}body{font:11pt/1.45 Inter,Arial,sans-serif;color:#14201f}h1{font-size:20pt;margin:0;color:#0f5c5c}h2{font-size:13pt;background:#0f5c5c;color:#fff;padding:5px 10px;border-radius:6px;margin:18px 0 8px;break-after:avoid}h2 small{font-weight:400;opacity:.85}
.note{margin:0 0 8px;color:#5d6b69;font-style:italic}.q{margin:0 0 9px;break-inside:avoid}.keep{break-inside:avoid}.q ol{margin:3px 0 0;padding-left:26px}.q li{margin:1px 0}
.t{display:inline-block;background:#dcecea;color:#0f5c5c;font-weight:700;font-size:8.5pt;border-radius:9px;padding:0 7px;margin-right:6px}
.m{width:100%;border-collapse:collapse;margin-top:4px}.m td{vertical-align:top;width:50%;padding:4px 8px;border:1px solid #e3e1da}.d svg{width:360px;display:block;margin:6px auto}
.box{height:200px;border:1.5px dashed #9fb0ad;border-radius:8px;margin-top:6px}.lines{height:95px;background:repeating-linear-gradient(#fff 0 22px,#cfd6d4 22px 23px);margin-top:4px}
.hd{display:flex;justify-content:space-between;border-bottom:2px solid #0f5c5c;padding-bottom:8px;margin-bottom:6px}.disc{background:#fdf1db;color:#7a4d00;padding:8px 10px;border-radius:6px;font-size:9.5pt}
.tdiv{color:#0f5c5c;font-weight:700;font-size:10pt;border-bottom:1.5px solid #9fc7c3;margin:12px 0 7px;padding-bottom:2px;break-after:avoid}.k{margin:0 0 6px;break-inside:avoid;font-size:10pt}.k .w{color:#5d6b69;font-size:9pt}.k .tr{color:#b06d00;font-size:9pt}'''
head = f'''<div class="hd"><div><h1>ERSC 2101 — Comprehensive Mock Final (Mock 03)</h1>Introduction to Geology I · Sultan Qaboos University</div><div style="text-align:right">Total: <b>{total} marks</b><br>{n} questions · Suggested time: 2 h 45 min<br>Name: ____________________</div></div>
<p class="disc">Practice exam built from the course practice collections and the study guide. It is longer than the real paper on purpose. It is <b>not</b> a prediction of the actual exam. Each question shows its topic number (e.g. <b>T8</b>). Topics: ''' + ' · '.join(f'T{t}:{cov[t]}' for t in TOP) + '</p>'
pathlib.Path('/home/user/GEO/exam-prep/mock-exams/MOCK_EXAM_03.html').write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Mock 03</title><style>{CSS}</style></head><body>{head}{"".join(P)}</body></html>')
KK = ''.join(f'<div class="k"><span class="t">T{q["topic"]}</span><b>{i}.</b> {a}' + (f'<div class="tr">⚠ Trap: {e(q["trap"])}</div>' if q.get('trap') else '') + (f'<div class="w">{e(q["why"])}</div>' if q.get('why') and q['type'] in ('mcq', 'fill') else '') + f'<div class="w">Source: {"real Quiz 1 Spring 2025" if q["id"] == "Quiz1-Sp25" else "Dr. Amani notes Ch.1" if q["id"] == "DrAmani-Notes-Ch1" else "practice collection" if q["origin"] == "source" else "generated from study guide"} · {q["id"]}</div></div>' for i, q, a in K)
pathlib.Path('/home/user/GEO/exam-prep/mock-exams/MOCK_EXAM_03_KEY.html').write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Mock 03 Key</title><style>{CSS}</style></head><body><h1>Mock 03 — Answer Key & Marking Scheme</h1><p class="disc">Total {total} marks. Grade bands for self-check: ≥90% A range. Review every wrong answer by topic tag.</p>{KK}</body></html>')
print(n, total, dict(cov), collections.Counter(q['origin'] for _, q, _ in K))
