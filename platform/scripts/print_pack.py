"""3 print files: questions booklet, Mock 03, answers booklet (plan order, page-numbered, with index)."""
import re, pathlib, subprocess, tempfile
from pypdf import PdfReader, PdfWriter
M = pathlib.Path('/home/user/GEO/exam-prep/mock-exams'); OUT = pathlib.Path('/home/user/GEO/exam-prep/PRINT'); TMP = pathlib.Path(tempfile.mkdtemp())
def R(html, name, mg='13'):
    (TMP / f'{name}.html').write_text(html)
    subprocess.run(['node', 'scripts/pdf_render.js', str(TMP / f'{name}.html'), str(TMP / f'{name}.pdf'), mg], check=True)
    return TMP / f'{name}.pdf'
qa, ka = (M / 'TOPIC_PACKS.html').read_text(), (M / 'TOPIC_PACKS_KEY.html').read_text()
css = re.search(r'<style>(.*?)</style>', qa, re.S).group(1)
sec = lambda h: {int(m.group(1)): m.group(0) for m in re.finditer(r'<h2>T(\d+) — .*?(?=<h2>|</body>)', h, re.S)}
Q, K = sec(qa), sec(ka)
AR = {8: 'البراكين', 14: 'جيولوجيا عُمان', 1: 'المقدمة وأصل الأرض', 2: 'الصفائح', 3: 'دورة الصخور وتركيب الأرض', 4: 'التراكيب', 5: 'الزلازل وباطن الأرض', 6: 'المعادن', 7: 'الصخور النارية', 9: 'الصخور الرسوبية', 10: 'الصخور المتحولة'}
WHEN = {8: 'الأربعاء 3:30', 14: 'الأربعاء 7:00', 1: 'الأربعاء 8:00 م', 'WB': 'الخميس 9:20 – 2:20', 2: 'الخميس 2:30', 3: 'الخميس 3:45', 4: 'الخميس 5:30', 5: 'الجمعة 8:30', 6: 'الجمعة 9:45', 7: 'الجمعة 10:45', 9: 'الجمعة 11:35', 10: 'الجمعة 11:35'}
def doc(body, extra=''): return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}{extra}</style></head><body>{body}</body></html>'
def topic_pages(pdf, topics):            # first page of each topic header inside a part
    txt = [p.extract_text() or '' for p in PdfReader(str(pdf)).pages]; res = {}
    for t in topics:
        res[t] = next(i for i, x in enumerate(txt) if re.search(rf'(^|\n)T{t} — ', x) and t not in res)
    return res
def cover(title, sub, rows, name):
    tr = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td><b>{d}</b></td></tr>' for a, b, c, d in rows)
    html = f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>/*FONTS*/body{{font-family:Tajawal,Inter,sans-serif;color:#1f2a29;font-size:12.5px}}h1{{color:#0f5c5c;font-size:26px;margin:0 0 4px}}.s{{color:#5d6b69;margin-bottom:14px}}
table{{border-collapse:collapse;width:100%}}td,th{{border:1px solid #cfd9d8;padding:7px 9px;text-align:right}}th{{background:#e3efee}}.n{{background:#fdf6e3;border-right:5px solid #c9a227;padding:9px 12px;border-radius:6px;margin-top:14px;line-height:1.8}}</style></head><body>
<h1>{title}</h1><div class="s">{sub}</div><table><tr><th>الموضوع</th><th>الأسئلة</th><th>متى في الخطة</th><th>الصفحة</th></tr>{tr}</table>{rows and ''}</body></html>'''
    return html
def stamp(parts, label, out, skip_first=True):
    w = PdfWriter()
    for p in parts:
        for pg in PdfReader(str(p)).pages: w.add_page(pg)
    N = len(w.pages)
    ov = ''.join(f'<div class="pg"><span>{label} · {i} / {N}</span></div>' for i in range(1, N + 1))
    ovp = R(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>@page{{size:A4;margin:0}}body{{margin:0}}.pg{{height:297mm;position:relative;page-break-after:always}}.pg span{{position:absolute;bottom:5mm;left:12mm;font:8px Arial;color:#7a8a88}}</style></head><body>{ov}</body></html>', 'ov_' + out.stem, '0')
    O = PdfReader(str(ovp))
    for i, pg in enumerate(w.pages):
        if not (skip_first and i == 0): pg.merge_page(O.pages[i])
    w.write(str(out)); return N
# ---------- questions booklet ----------
A, B = [8, 14, 1], [2, 3, 4, 5, 6, 7, 9, 10]
qa1 = R(doc(''.join(Q[t] for t in A)), 'q1'); qa2 = R(doc(''.join(Q[t] for t in B)), 'q2')
wb = M / 'T12_T13_WORKBOOK.pdf'
n1, nw = len(PdfReader(str(qa1)).pages), len(PdfReader(str(wb)).pages)
p1, p2 = topic_pages(qa1, A), topic_pages(qa2, B)
start = {t: 2 + p1[t] for t in A}; start['WB'] = 2 + n1; start.update({t: 2 + n1 + nw + p2[t] for t in B})
cnt = {t: Q[t].count('<div class="q">') for t in Q}
rows = [(f'T{t} {AR[t]}', cnt[t], WHEN[t], start[t]) for t in A] + [('T12 + T13 كراسة التأريخ (تطبيق ورسم)', 46, WHEN['WB'], start['WB'])] + [(f'T{t} {AR[t]}', cnt[t], WHEN[t], start[t]) for t in B]
cv = R(cover('📘 كتيّب الأسئلة — مرتب حسب الخطة', f'ERSC 2101 · {sum(cnt.values()) + 46} سؤالًا · كل موضوع يبدأ بصفحة جديدة · الإجابات في "كتيّب الإجابات" · كل الأسئلة تدريب، ومو توقّع للاختبار', rows, 'c1'), 'cover1')
N1 = stamp([cv, qa1, wb, qa2], 'Questions Booklet', OUT / '1_QUESTIONS_BOOKLET.pdf')
# ---------- Mock 03 ----------
(OUT / '2_MOCK_03_FRIDAY_3PM.pdf').write_bytes((M / 'MOCK_EXAM_03.pdf').read_bytes())
# ---------- answers booklet ----------
kx = 'h2{break-before:auto!important}'
ka1 = R(doc(''.join(K[t] for t in A), kx), 'k1'); ka2 = R(doc(''.join(K[t] for t in B), kx), 'k2')
wk, mk = M / 'T12_T13_WORKBOOK_KEY.pdf', M / 'MOCK_EXAM_03_KEY.pdf'
k1, nwk, k2n = len(PdfReader(str(ka1)).pages), len(PdfReader(str(wk)).pages), len(PdfReader(str(ka2)).pages)
q1, q2 = topic_pages(ka1, A), topic_pages(ka2, B)
ks = {t: 2 + q1[t] for t in A}; ks['WB'] = 2 + k1; ks.update({t: 2 + k1 + nwk + q2[t] for t in B}); ks['MOCK'] = 2 + k1 + nwk + k2n
rows = [(f'T{t} {AR[t]}', cnt[t], WHEN[t], ks[t]) for t in A] + [('T12 + T13 كراسة التأريخ', 46, WHEN['WB'], ks['WB'])] + [(f'T{t} {AR[t]}', cnt[t], WHEN[t], ks[t]) for t in B] + [('Mock 03 (الاختبار التجريبي)', 141, 'الجمعة 6:30 بعد الاختبار', ks['MOCK'])]
cv2 = R(cover('📕 كتيّب الإجابات', 'لا تفتحه إلا بعد ما تخلص أسئلة الموضوع كاملة · كل خطأ يروح لسجل الأخطاء مع درجة ثقتك', rows, 'c2'), 'cover2')
N3 = stamp([cv2, ka1, wk, ka2, mk], 'Answer Booklet', OUT / '3_ANSWERS_BOOKLET.pdf')
print('booklet', N1, 'mock', len(PdfReader(str(M / 'MOCK_EXAM_03.pdf')).pages), 'answers', N3); print(start); print(ks)
