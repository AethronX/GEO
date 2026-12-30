"""Split topic packs per topic (questions + key at the end) and number every question file in plan order."""
import re, pathlib, shutil
M = pathlib.Path('/home/user/GEO/exam-prep/mock-exams'); OUT = pathlib.Path('/home/user/GEO/exam-prep/QUESTIONS_IN_PLAN_ORDER'); OUT.mkdir(exist_ok=True)
qa, ka = (M / 'TOPIC_PACKS.html').read_text(), (M / 'TOPIC_PACKS_KEY.html').read_text()
css = re.search(r'<style>(.*?)</style>', qa, re.S).group(1)
sec = lambda h: {int(m.group(1)): m.group(0) for m in re.finditer(r'<h2>T(\d+) — .*?(?=<h2>|</body>)', h, re.S)}
Q, K = sec(qa), sec(ka)
NAMES = {8: 'Volcanoes', 14: 'Oman_Geology', 1: 'Intro_Origin_of_Earth', 2: 'Plate_Tectonics', 3: 'Rock_Cycle_Earth_Structure', 4: 'Geological_Structures', 5: 'Earthquakes_Interior', 6: 'Minerals', 7: 'Igneous_Rocks', 9: 'Sedimentary_Rocks', 10: 'Metamorphic_Rocks'}
WHEN = {8: 'الأربعاء 3:30', 14: 'الأربعاء 7:00', 1: 'الأربعاء 8:00 م', 2: 'الخميس 2:30', 3: 'الخميس 3:45', 4: 'الخميس 5:30', 5: 'الجمعة 8:30', 6: 'الجمعة 9:45', 7: 'الجمعة 10:45', 9: 'الجمعة 11:35', 10: 'الجمعة 11:35'}
ORDER = [(8,), (14,), (1,), 'WB', (2,), (3,), (4,), (5,), (6,), (7,), (9, 10)]
extra = 'h2{break-before:auto!important}.kh{break-before:page;color:#a12b26}.when{background:#fff3c4;padding:6px 10px;border-radius:6px;font-size:10pt}'
jobs, n = [], 0
for item in ORDER:
    n += 1
    if item == 'WB':
        for f, suf in [('T12_T13_WORKBOOK', ''), ('T12_T13_WORKBOOK_KEY', '_KEY')]:
            shutil.copy(M / f'{f}.pdf', OUT / f'{n:02d}_T12_T13_Dating_Workbook{suf}.pdf')
        continue
    name = f'{n:02d}_' + '_'.join(f'T{t}_{NAMES[t]}' for t in item)
    body = ''.join(Q[t] for t in item); key = ''.join(K[t] for t in item)
    cnt = body.count('<div class="q">')
    when = ' و '.join(dict.fromkeys(WHEN[t] for t in item))
    html = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{name}</title><style>{css}{extra}</style></head><body>'
            f'<h1>{" + ".join("T"+str(t) for t in item)} — Practice Pack ({cnt} questions)</h1>'
            f'<p class="when" dir="rtl">⏰ وقته في الخطة: {when}. حل كل الأسئلة أولًا، وبعدها افتح المفتاح في آخر الملف. اختر درجة ثقتك (1 / 2 / 3) جنب كل سؤال قبل ما تجاوب.</p>'
            f'{body}<h1 class="kh">Answer Key</h1>{key}</body></html>')
    (OUT / f'{name}.html').write_text(html); jobs.append(name)
n += 1; shutil.copy(M / 'MOCK_EXAM_03.pdf', OUT / f'{n:02d}_MOCK_03_Friday_3pm.pdf'); shutil.copy(M / 'MOCK_EXAM_03_KEY.pdf', OUT / f'{n:02d}_MOCK_03_Friday_3pm_KEY.pdf')
P = pathlib.Path('/home/user/GEO/print-pdf')
for f, new in [('05_Mock_Exam_01', '90_EXTRA_Mock_01'), ('06_Mock_Exam_01_KEY', '90_EXTRA_Mock_01_KEY'), ('07_Mock_Exam_02', '91_EXTRA_Mock_02'), ('08_Mock_Exam_02_KEY', '91_EXTRA_Mock_02_KEY'), ('03_Question_Bank', '92_EXTRA_Question_Bank'), ('04_Question_Bank_ANSWERS', '92_EXTRA_Question_Bank_ANSWERS')]:
    shutil.copy(P / f'{f}.pdf', OUT / f'{new}.pdf')
print('\n'.join(jobs))
