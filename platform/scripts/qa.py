"""Question-bank quality audit. Adds bloom, family, review_status, review_note to content/questions.json and writes content/QA_REPORT.md.
Nothing is deleted: doubtful items are marked review_status = needs_review and excluded from formal exams."""
import json, re, collections, difflib, pathlib
P = pathlib.Path(__file__).resolve().parent.parent / 'content'
Q = json.loads((P / 'questions.json').read_text())
norm = lambda s: re.sub(r'[^a-z0-9 ]', ' ', s.lower()).split()
def bloom(q):
    t, s = q['type'], q['q'].lower()
    if q['type'] in ('draw', 'label'): return 'apply'
    if q['type'] == 'short': return 'analyze' if re.search(r'sequence|history|order', s) else 'apply' if re.search(r'find|age|\d', s) else 'understand'
    if q['type'] == 'match': return 'understand'
    if re.search(r'half-li|ratio|remain|how many|percent|%|d/p', s): return 'apply'
    if re.search(r'except|not |why|best describes|which statement', s): return 'understand'
    return 'remember'
notes = collections.defaultdict(list)
# 1. exact / near duplicates among SOURCE items (generated families handled separately)
seen = {}
for q in Q:
    q['family'] = q['id'][:8] if q['id'].startswith('F-') else q['id']
    q['bloom'] = bloom(q)
    key = ' '.join(norm(q['q']))
    if key in seen and seen[key]['family'] != q['family'] and seen[key]['answer'] == q['answer']: notes[q['id']].append(f"duplicate wording of {seen[key]['id']}")
    else: seen.setdefault(key, q)
src = [q for q in Q if q['origin'] == 'source']
for i, a in enumerate(src):
    for b in src[i+1:]:
        if a['type'] == b['type'] and a['answer'] == b['answer'] and difflib.SequenceMatcher(None, a['q'].lower(), b['q'].lower()).ratio() > 0.9 and a['q'] != b['q']:
            notes[b['id']].append(f"near-duplicate of {a['id']}")
# 2. confidence / corrupted source
for q in Q:
    if q['conf'] == 'low': notes[q['id']].append('low-confidence answer (corrupted or disputed source)')
    if q.get('flags') and re.search(r'illegible|reversed|corrupt|garbled', q['flags'], re.I): notes[q['id']].append('source text problem: ' + q['flags'])
# 3. MCQ distractor quality
for q in Q:
    if q['type'] != 'mcq' or not q['options']: continue
    i = 'abcde'.index(q['answer'][0]); opts = q['options']; ans = opts[i]
    if len(set(o.strip().lower() for o in opts)) < len(opts): notes[q['id']].append('identical options')
    others = [len(o) for j, o in enumerate(opts) if j != i]
    if others and len(ans) > 1.8 * max(others) and len(ans) > 25: notes[q['id']].append('answer much longer than distractors (length clue)')
    if any(ans.lower() in o.lower() and o != ans for o in opts if len(ans) > 3): notes[q['id']].append('answer text contained in a distractor')
# 4. fill-ins whose answer is a phrase (hard to auto-grade) → warn only
for q in Q:
    if q['type'] == 'fill' and len(q['answer'].split()) > 4: notes[q['id']].append('long free-text answer; auto-grading may be strict (manual override available)')
for q in Q:
    n = notes.get(q['id'], [])
    hard = [x for x in n if not x.startswith('long free-text')]
    q['review_status'] = 'needs_review' if hard else 'ok'
    q['review_note'] = '; '.join(n)
(P / 'questions.json').write_text(json.dumps(Q, ensure_ascii=False))
# report
fam = collections.Counter(q['family'] for q in Q)
L = ['# Question Bank QA Report', '', f'Total items: **{len(Q)}** · source: {len(src)} · generated: {len(Q)-len(src)}',
     f'Independent items (fact families + standalone): **{len(fam)}** — generated facts appear as 4 linked forms (MCQ, fill, TF-true, TF-false). The engine never serves two forms of the same family in one session or exam.',
     f"Marked needs_review: **{sum(q['review_status']=='needs_review' for q in Q)}** (kept, excluded from formal exams)", '',
     '## Bloom level distribution', *[f'- {k}: {v}' for k, v in collections.Counter(q['bloom'] for q in Q).most_common()],
     '', '> Honest reading: most items test **remember/understand**. Apply/analyze coverage comes from calculations, labelling, drawing and short answers and still needs expansion.',
     '', '## By type', *[f'- {k}: {v}' for k, v in collections.Counter(q['type'] for q in Q).most_common()],
     '', '## Items needing review', '| id | topic | issue |', '|---|---|---|',
     *[f"| {q['id']} | {q['topic']} | {q['review_note']} |" for q in Q if q['review_status'] == 'needs_review'],
     '', '## Method', '- Exact wording duplicates across different families; near-duplicates (similarity > 0.9) among source items.',
     '- Low-confidence or corrupted source answers.', '- MCQ: identical options, length clue, answer embedded in distractor.',
     '- Generated facts were checked against the study guide; topics without course slides keep confidence medium/flag "verify with slides".']
(P / 'QA_REPORT.md').write_text('\n'.join(L))
print('\n'.join(L[:12]))
