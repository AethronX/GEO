"""Topic packs: extra questions per topic, excluding everything already used in Mock 03."""
import json, re, random, html, pathlib, collections
random.seed(31)
d = pathlib.Path('/home/user/GEO/exam-prep/mock-exams'); e = html.escape
used = set(re.findall(r'· ([A-Z]-[\w-]+|F-\d\d-\d+\w|G-\d\d-\w+)</div>', (d / 'MOCK_EXAM_03_KEY.html').read_text()))
Q = [q for q in json.load(open('content/questions.json')) if q['review_status'] == 'ok' and not q.get('dup_of') and q['id'] not in used and q['type'] in ('mcq', 'tf', 'fill', 'multi', 'short', 'match')]
usedfam = {q['family'] for q in json.load(open('content/questions.json')) if q['id'] in used}
T = {t['n']: t for t in json.load(open('content/topics.json'))}
ORDER = [8, 14, 1, 2, 3, 4, 5, 6, 7, 9, 10]
P, K, tot = [], [], 0
for t in ORDER:
    pool = [q for q in Q if q['topic'] == t]; random.shuffle(pool)
    pool.sort(key=lambda q: (q['family'] in usedfam, q['origin'] != 'source'))   # new facts first, then source items
    picked, fam = [], set()
    for q in pool:
        if len(picked) >= 30: break
        if q['family'] in fam: continue
        fam.add(q['family']); picked.append(q)
    picked.sort(key=lambda q: ['mcq', 'multi', 'tf', 'fill', 'match', 'short'].index(q['type']))
    P.append(f'<h2>T{t} — {e(T[t]["en"])} <small>({len(picked)} questions)</small></h2>'); K.append(f'<h2>T{t} — {e(T[t]["en"])}</h2>')
    for i, q in enumerate(picked, 1):
        tot += 1; lab = f'T{t}.{i}'
        if q['type'] in ('mcq', 'multi'):
            body = e(q['q']) + '<ol type="a">' + ''.join(f'<li>{e(o)}</li>' for o in q['options']) + '</ol>'
            ans = q['answer'] if q['type'] == 'multi' else f'({q["answer"]}) ' + e(q['options']['abcde'.index(q['answer'][0])])
        elif q['type'] == 'tf': body = e(q['q']) + ' (&nbsp;&nbsp;&nbsp;) <i class="h">if false, correct it</i>'; ans = 'TRUE' if q['answer'].upper().startswith('T') else 'FALSE'
        elif q['type'] == 'fill': body = e(q['q']).replace('______', '<u>' + '&nbsp;' * 22 + '</u>'); ans = e(q['answer'])
        elif q['type'] == 'match':
            R = [p[1] for p in q['pairs']]; random.shuffle(R)
            body = e(q['q']) + '<table class="m"><tr><td>' + ''.join(f'<div>{j+1}. {e(p[0])} ___</div>' for j, p in enumerate(q['pairs'])) + '</td><td>' + ''.join(f'<div>{"ABCDEF"[j]}. {e(r)}</div>' for j, r in enumerate(R)) + '</td></tr></table>'
            ans = ' · '.join(f'{j+1}→{"ABCDEF"[R.index(p[1])]}' for j, p in enumerate(q['pairs']))
        else: body = e(q['q']) + '<div class="lines"></div>'; ans = e(q['answer']) + '<br><i>Marking: ' + ' | '.join(e(r) for r in q['rubric']) + '</i>'
        P.append(f'<div class="q"><b>{lab}</b> {body}</div>')
        K.append(f'<div class="k"><b>{lab}</b> {ans}' + (f'<div class="w">{e(q["why"])}</div>' if q.get('why') else '') + (f'<div class="tr">⚠ {e(q["trap"])}</div>' if q.get('trap') else '') + '</div>')
CSS = '''@page{size:A4}body{font:10.5pt/1.42 Arial,sans-serif;color:#14201f}h1{color:#0f5c5c;font-size:19pt;margin:0}h2{background:#0f5c5c;color:#fff;padding:5px 10px;border-radius:6px;font-size:12.5pt;margin:16px 0 8px;break-before:page;break-after:avoid}h2 small{font-weight:400;opacity:.85}
h1+p+p+h2{break-before:auto}.q{margin:0 0 8px;break-inside:avoid}.q ol{margin:2px 0 0;padding-left:24px}.h{color:#8a9896;font-size:8.5pt}.m{width:100%;border-collapse:collapse}.m td{vertical-align:top;width:50%;border:1px solid #e3e1da;padding:3px 7px}
.lines{height:80px;background:repeating-linear-gradient(#fff 0 22px,#cfd6d4 22px 23px)}.disc{background:#fdf1db;color:#7a4d00;padding:8px 10px;border-radius:6px;font-size:9.5pt}.k{margin:0 0 6px;break-inside:avoid}.w{color:#5d6b69;font-size:9pt}.tr{color:#b06d00;font-size:9pt}'''
head = f'<h1>Topic Packs — Extra Practice</h1><p>{tot} NEW questions (none of them appear in Mock 03) · one pack per topic · T12/T13 are in their own workbook</p><p class="disc">Use: after studying a topic, solve its pack, then check the key and write every mistake on your "أخطائي" sheet. T1–T5, T8, T14 are built from general references — if your notes say otherwise, trust your notes.</p>'
(d / 'TOPIC_PACKS.html').write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Topic packs</title><style>{CSS}</style></head><body>{head}{"".join(P)}</body></html>')
(d / 'TOPIC_PACKS_KEY.html').write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Topic packs key</title><style>{CSS}</style></head><body><h1>Topic Packs — Answer Key</h1><p></p><p></p>{"".join(K)}</body></html>')
print(tot, len(used))
