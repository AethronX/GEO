# Builds GEOLOGY_A_PLUS_STUDY_PACK from the curated past-paper question families.
# Run from repo root:  python3 platform/scripts/pastexams/build_pack.py
import sys, os, base64, json, html, collections, subprocess, pathlib, math
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import fixes  # noqa  (loads bank_a + bank_b + verified corrections)
from bank_a import FAM
from sources import SOURCES, source_of, FINALS
from crops import CROPS
import mock
ROOT = HERE.parents[2]; OUT = ROOT / 'exam-prep' / 'GEOLOGY_A_PLUS_STUDY_PACK'; TMP = OUT / '_html'
TMP.mkdir(parents=True, exist_ok=True)
e = lambda s: html.escape(str(s))
TN = {1: 'Intro & Origin of the Earth', 2: 'Plate Tectonics', 3: 'Rock Cycle & Earth Structure', 4: 'Geological Structures', 5: 'Earthquakes & Interior',
      6: 'Minerals', 7: 'Igneous Rocks', 8: 'Volcanoes', 9: 'Sedimentary Rocks', 10: 'Metamorphic Rocks', 12: 'Relative Dating', 13: 'Absolute Dating', 14: 'Geology of Oman'}
TAR = {1: 'المقدمة وأصل الأرض', 2: 'تكتونية الصفائح', 3: 'دورة الصخور وتركيب الأرض', 4: 'التراكيب الجيولوجية', 5: 'الزلازل وباطن الأرض', 6: 'المعادن', 7: 'الصخور النارية',
       8: 'البراكين', 9: 'الصخور الرسوبية', 10: 'الصخور المتحولة', 12: 'التأريخ النسبي', 13: 'التأريخ المطلق', 14: 'جيولوجيا عُمان'}
TYPE_AR = {'MCQ': 'اختيار من متعدد', 'MCQ-multi': 'اختيار متعدد (Select one or more)', 'T/F': 'صح / خطأ', 'Fill': 'أكمل الفراغ', 'Short': 'إجابة قصيرة', 'Calc': 'مسألة حسابية',
           'Diagram': 'سؤال على رسم', 'Sketch': 'ارسم / رتّب'}
CROP_OF = collections.defaultdict(list)
for n, g, box, rot, fams, cap in CROPS:
    for f in fams: CROP_OF[f].append(f'{n}_g{g:03d}')

# ---------- metrics ----------
def same(t): return t.startswith('(same') or t.startswith('(copy')
for f in FAM:
    pages = sorted(set(p for p, _ in f['variants']))
    srcs = sorted(set(source_of(p) for p in pages) - {None})
    f['pages'], f['srcs'] = pages, srcs
    f['occ'] = len(f['variants']); f['nsrc'] = len(srcs); f['fin'] = len(set(srcs) & FINALS)
    f['exact'] = 1 + sum(1 for _, t in f['variants'] if same(t))
    f['score'] = round(3 * f['nsrc'] + 2.5 * f['fin'] + 0.5 * min(f['occ'], 12), 1)
RANK = sorted(FAM, key=lambda f: (-f['score'], -f['nsrc'], f['id']))
for i, f in enumerate(RANK, 1):
    f['rank'] = i; f['tier'] = 'A' if i <= 30 else ('B' if i <= 70 else 'C')
TOT = sum(f['occ'] for f in FAM)
occ_t = collections.Counter(); fin_t = collections.Counter(); fam_t = collections.Counter(); typ = collections.Counter(); src_occ = collections.Counter()
for f in FAM:
    fam_t[f['topic']] += 1; typ[f['type']] += f['occ']
    for p, _ in f['variants']:
        s = source_of(p); occ_t[f['topic']] += 1; src_occ[s] += 1
        if s in FINALS: fin_t[f['topic']] += 1
FIN_TOT = sum(fin_t.values())
pct = lambda a, b: round(100 * a / b, 1) if b else 0
TOPICS = sorted(TN)

# ---------- html helpers ----------
CSS = '''/*FONTS*/@page{size:A4;margin:13mm 12mm 14mm}
body{font-family:Tajawal,Inter,sans-serif;color:#1d2726;font-size:11.4px;line-height:1.65;margin:0}
h1{font-size:23px;color:#0e5a57;margin:0 0 2px}h2{font-size:15px;color:#fff;background:#0e5a57;padding:5px 11px;border-radius:7px;margin:16px 0 8px;break-after:avoid}
h3{font-size:12.5px;color:#0e5a57;margin:12px 0 5px;break-after:avoid;border-bottom:1.5px solid #cfe3e0;padding-bottom:2px}
.sub{color:#5b6866;margin:0 0 10px}.note{background:#fff8e6;border-right:4px solid #e3a21a;padding:6px 10px;border-radius:6px;margin:8px 0}
.ok{background:#eaf6f1;border-right:4px solid #2e8b6a;padding:6px 10px;border-radius:6px;margin:8px 0}
table{border-collapse:collapse;width:100%;margin:6px 0 10px;font-size:10.6px}th,td{border:1px solid #dfe6e4;padding:3px 6px;vertical-align:top}th{background:#eef5f4;color:#0e5a57}
.en{direction:ltr;text-align:left;unicode-bidi:isolate;font-family:Inter,Tajawal,sans-serif}
.bar{height:10px;background:#2f8f86;border-radius:3px;display:inline-block;vertical-align:middle}.bar.f{background:#e3a21a}
.card{border:1px solid #dfe6e4;border-radius:9px;padding:7px 10px;margin:0 0 8px;break-inside:avoid}
.tag{display:inline-block;font-size:9.5px;border-radius:9px;padding:0 7px;margin-left:4px;background:#e6f1ef;color:#0e5a57;font-weight:700}
.tA{background:#c0392b;color:#fff}.tB{background:#e3a21a;color:#fff}.tC{background:#9aa8a6;color:#fff}.nv{background:#fde2e1;color:#a5281b}
.q{direction:ltr;text-align:left;font-family:Inter,Tajawal,sans-serif;font-size:10.8px;margin:2px 0}
.v{direction:ltr;text-align:left;font-family:Inter,Tajawal,sans-serif;font-size:10px;color:#344;margin:1px 0;padding-left:8px;border-left:2px solid #cfe3e0}
.ans{margin:3px 0}.ans b{color:#0e5a57}.small{font-size:9.8px;color:#5b6866}.pg{font-family:Inter;font-size:9.5px;color:#0e5a57}
ol.en li{margin:2px 0}.cover{border:2px solid #0e5a57;border-radius:12px;padding:14px 16px;margin-bottom:12px}
img.crop{max-width:100%;max-height:205mm;display:block;margin:4px auto;border:1px solid #ccd}
.pb{break-before:page}'''
def page(title, body):
    return f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>{e(title)}</title><style>{CSS}</style></head><body>{body}</body></html>'
def render(name, body, title):
    h = TMP / f'{name}.html'; h.write_text(page(title, body), encoding='utf-8')
    subprocess.run(['node', str(ROOT / 'platform/scripts/pdf_render.js'), str(h), str(OUT / f'{name}.pdf'), '0'], check=True, cwd=str(ROOT / 'platform'))
def tags(f):
    t = f'<span class="tag t{f["tier"]}">أولوية {f["tier"]}</span><span class="tag">T{f["topic"]}</span><span class="tag">{e(TYPE_AR.get(f["type"], f["type"]))}</span>'
    t += f'<span class="tag">تكرر في {f["nsrc"]} اختبار/مصدر · {f["occ"]} مرة</span>'
    if f['fin']: t += '<span class="tag tB">ظهر في فاينل</span>'
    if f['verify']: t += '<span class="tag nv">NEEDS VERIFICATION</span>'
    return t
def pages_str(f): return ', '.join(f'g{p:03d}' for p in f['pages'])
def variants_html(f, limit=None):
    vs = f['variants'] if limit is None else f['variants'][:limit]
    s = ''.join(f'<div class="v"><span class="pg">g{p:03d} · {e(source_of(p))}</span> — {e(t)}</div>' for p, t in vs)
    if limit and len(f['variants']) > limit: s += f'<div class="small">+ {len(f["variants"]) - limit} صيغ/نسخ أخرى في الملف 03</div>'
    return s
def fam_card(f, limit=None, show_q=True):
    c = f'<div class="card"><div>{tags(f)}</div><div style="margin:3px 0"><b>{e(f["id"])} — <span class="en">{e(f["concept"])}</span></b></div>'
    if show_q: c += f'<div class="q"><b>Original:</b> {e(f["variants"][0][1])}</div>'
    c += f'<div class="ans"><b>الإجابة:</b> <span class="en">{e(f["answer"])}</span>' + (' <span class="tag nv">NEEDS VERIFICATION</span>' if f['verify'] else '') + '</div>'
    c += f'<div class="ans"><b>الشرح:</b> {e(f["why"])}</div>'
    if f['trap']: c += f'<div class="ans"><b>⚠️ فخ الصياغة:</b> {e(f["trap"])}</div>'
    c += f'<div class="small" style="margin-top:3px"><b>كل الصيغ الأصلية ومصادرها:</b></div>{variants_html(f, limit)}'
    if CROP_OF.get(f['id']): c += f'<div class="small">صورة أصلية: {", ".join(CROP_OF[f["id"]])} (الملف 04)</div>'
    return c + '</div>'

# ---------- 01 report ----------
def r01():
    B = ['<div class="cover"><h1>01 — تقرير ذكاء الاختبار</h1><div class="sub">ERSC 2101 · تحليل 260 صفحة من اختبارات SQU السابقة · كل استنتاج معه أرقام الصفحات الأصلية (gNNN = رقم الصفحة في الملفات الخمسة مجتمعة)</div>',
         '<div class="note"><b>تنبيه أمانة:</b> هذا تحليل لتكرار فعلي في أوراق سابقة، وليس معرفة بأسئلة اختبارك القادم. الأوراق من سنوات ومدرّسين مختلفين (1999، 2004، 2006، 2007، 2009، Spring 2020، SUM20، Spring21). القسم الأخير «توقّع تحليلي» مفصول بوضوح عن «التكرار الفعلي».</div></div>']
    B.append('<h2>1) ماذا تم تحليله</h2><table><tr><th>البند</th><th>العدد</th></tr>' + ''.join(f'<tr><td>{a}</td><td class="en">{b}</td></tr>' for a, b in [
        ('صفحات PDF (5 ملفات)', '260 (65 + 65 + 65 + 33 + 32)'), ('صفحات قُرئت بـ OCR', '260'),
        ('صفحات قُرئت بصريًا لأن OCR فشل فيها (صور جوال مقلوبة، شاشات داكنة، كتابة يد)', '135 + إعادة فحص 40 صفحة لتثبيت أرقام الصفحات'),
        ('صفحات كتاب مدرسي (ليست أسئلة)', '2 (g259–g260)'), ('مصادر / اختبارات مختلفة', f'{len(set(src_occ) - {None})}'),
        ('ظهور أسئلة مصنّفة (مع النسخ المكررة)', f'{TOT}'), ('عائلات أسئلة (نفس الفكرة بصيغ مختلفة)', f'{len(FAM)}'),
        ('عائلات تكررت في 3 مصادر أو أكثر', f'{sum(1 for f in FAM if f["nsrc"] >= 3)}'), ('عائلات ظهرت في ورقة فاينل', f'{sum(1 for f in FAM if f["fin"])}'),
        ('عائلات عليها NEEDS VERIFICATION', f'{sum(1 for f in FAM if f["verify"])}'), ('صور أصلية مقصوصة', f'{len(CROPS)}')]) + '</table>')
    B.append('<h3>المصادر</h3><table><tr><th>الرمز</th><th>المصدر</th><th>ظهور</th></tr>' + ''.join(
        f'<tr><td class="en">{k}</td><td class="en">{e(SOURCES[k])}</td><td>{src_occ[k]}</td></tr>' for k in sorted(SOURCES, key=lambda k: -src_occ[k]) if src_occ[k]) + '</table>')
    mx = max(pct(occ_t[t], TOT) for t in TOPICS)
    B.append('<h2>2) نسبة كل موضوع</h2><div class="small">الأخضر = كل الأوراق · البرتقالي = أوراق الفاينل فقط (FIN-W + FIN-2020، ' + str(FIN_TOT) + ' ظهور)</div><table><tr><th>الموضوع</th><th>كل الأوراق</th><th>الفاينل فقط</th><th>عائلات</th><th>عائلات تكررت ≥3</th></tr>')
    for t in sorted(TOPICS, key=lambda t: -occ_t[t]):
        a, b = pct(occ_t[t], TOT), pct(fin_t[t], FIN_TOT)
        B.append(f'<tr><td>T{t} {TAR[t]} <span class="small en">{TN[t]}</span></td><td><span class="bar" style="width:{a / mx * 90:.0f}px"></span> {a}%</td>'
                 f'<td><span class="bar f" style="width:{b / mx * 90:.0f}px"></span> {b}%</td><td>{fam_t[t]}</td><td>{sum(1 for f in FAM if f["topic"] == t and f["nsrc"] >= 3)}</td></tr>')
    B.append('</table>')
    B.append('<h2>3) أنواع الأسئلة</h2><table><tr><th>النوع</th><th>نسبة الظهور</th></tr>' + ''.join(
        f'<tr><td>{TYPE_AR.get(k, k)}</td><td><span class="bar" style="width:{pct(v, TOT) * 2.2:.0f}px"></span> {pct(v, TOT)}%</td></tr>' for k, v in typ.most_common()) + '</table>')
    B.append('<h3>هيكل ورقة الفاينل المكتوبة (FIN-W، g001–g011) — من الورقة نفسها</h3><table><tr><th>القسم</th><th>الدرجة</th><th>الصفحات</th></tr>' + ''.join(
        f'<tr><td class="en">{a}</td><td>{b}</td><td class="en">{c}</td></tr>' for a, b, c in [
            ('Q1 True / False', 16, 'g001–g002'), ('Q2 Fill in the blanks', 17, 'g002'), ('Q3 Select the BEST answer (MCQ)', 26, 'g003–g006'),
            ('Q4 Short questions (magma table, grain-size table, hardness order)', 23, 'g006–g007'), ('Q5 Diagrams: folds amplitude/wavelength, fault blocks', 11, 'g007–g008'),
            ('Q6 P & S velocity–depth graph (label)', 7, 'g008'), ('Q7 Geological time cross-section', 6, 'g009'), ('Q8 Matching list A/B', 8, 'g009'),
            ('Q9 Thinking: foliation, solar system diagram, decay graph', 14, 'g010–g011'), ('Q10 Tectono-stratigraphic sequence of Oman', 10, 'g011')]) +
        '<tr><th>المجموع</th><th>138</th><th></th></tr></table><div class="small">الأسئلة القائمة على رسم أو جدول أو ترتيب (Q4–Q10) = 79 من 138 درجة ≈ 57%. لذلك لا يكفي حفظ التعريفات.</div>')
    B.append('<h2>4) أكثر 20 مفهومًا تكرارًا — مع الأسئلة الأصلية</h2><div class="small">الترتيب حسب: عدد الاختبارات المختلفة × 3 + الظهور في الفاينل × 2.5 + عدد مرات الظهور × 0.5</div>')
    for f in RANK[:20]:
        B.append(f'<div class="card"><div>{tags(f)}</div><b>#{f["rank"]} {e(f["id"])} — <span class="en">{e(f["concept"])}</span></b>'
                 f'<div class="ans"><b>الإجابة:</b> <span class="en">{e(f["answer"])}</span></div>{variants_html(f, 4)}</div>')
    B.append('<h2>5) أنماط الممتحن في الصياغة (مع أمثلة أصلية)</h2><table><tr><th>النمط</th><th>كيف يظهر</th><th>أمثلة أصلية</th></tr>' + ''.join(
        f'<tr><td>{a}</td><td>{b}</td><td class="en">{c}</td></tr>' for a, b, c in [
            ('تغيير كلمة واحدة في عبارة T/F', 'نفس الجملة الصحيحة مع تبديل مصطلح واحد', 'g044 atmosphere↔ocean 97% · g072/g219 seismogram↔seismograph · g111 youngest↔oldest · g075 island arc · g040 reversed osmosis · g170 10× vs g160 32× energy'),
            ('تغيير الأرقام في نفس المسألة', 'العمر والسرعة يتغيران والطريقة ثابتة', 'g027/g073/g093/g256 (85 yr, 2 in) · g217 (82, 4.7) · g219 (88, 4.4) · g225 (64, 3.6) · half-life g003, g006, g013, g084, g195'),
            ('Select one or more', 'يجب اختيار كل الصحيح، والخيارات تتبدل', 'g025/g085/g119/g220/g226 divergent · g060/g066/g220/g225 P-waves · g043/g097/g099 evaporites · g121/g218/g221 disconformity · g218 index fossils'),
            ('NOT / EXCEPT', 'السؤال عن الخيار الخاطئ', 'g041/g051/g211 not decreasing viscosity · g031/g128/g167 subduction except · g190 viscosity EXCEPT · g005 NOT silicate · g006 not an agent'),
            ('None of the above / Both / All of the above', 'الجواب الصحيح أحيانًا غير مذكور باسمه', 'g004 aa lava → None of the above · g005 Both fragments & superposition · g150/g183 All of the above'),
            ('سياق عُماني', 'نزوى، الأفيوليت، الحواسنة، السلاسل A/B/C، جبل أخضر، Tertiary', 'g005 Nizwa · g011 Q10 · g047/g095/g124 Hawasina · g105/g129/g147 chromite B · g136/g258 Jabal Akhdar · g109/g144 Tertiary'),
            ('أسئلة رسم / جدول', 'nomogram، مقطع جيولوجي، منحنى تحلل، دورة صخور، طيات', 'g004 · g005 · g007–g011 · g035 · g067/g223 · g164/g165 · g196 · g198'),
            ('ارسم وسمِّ', 'صدع عادي ومعكوس، أخدود، طيات، عدم توافق، pillow lava', 'g011 10.D · g180 E · g198'),
            ('مطابقة قوائم', 'List A ↔ List B مع خيار None', 'g009 Q8 · g184 · g189 · g039')]) + '</table>')
    B.append('<h2>6) نقاط ضعف تكشفها الأوراق المصححة</h2><div class="small">أخطاء الطلاب المؤشَّر عليها بـ ✗ في الأوراق نفسها، أي أماكن يخسر فيها الطلاب الدرجات فعلًا.</div><table><tr><th>الخطأ</th><th>الصحيح</th><th>الصفحة</th></tr>' + ''.join(
        f'<tr><td class="en">{a}</td><td class="en">{b}</td><td class="en">{c}</td></tr>' for a, b, c in [
            ('sorting written as "sphericity"', 'sorting', 'g086/g126/g141/g146'), ('oldest→youngest: Precambrian-Cenozoic-Mesozoic-Paleozoic', 'Precambrian-Paleozoic-Mesozoic-Cenozoic', 'g004'),
            ('beta decay: both atomic & mass number +1', 'atomic number +1 only', 'g004'), ('Nizwa road cut → reverse fault', 'check hanging wall: moved down → normal', 'g005'),
            ('Kilauea → stratovolcano', 'shield volcano', 'g006'), ('hardness order with gypsum after quartz', 'Corundum > Quartz > Fluorite > Calcite > Gypsum > Talc', 'g007'),
            ('foliation "develops by weathering and erosion"', 'parallel alignment of platy minerals under differential stress', 'g010'),
            ('ophiolite listed top→bottom', 'bottom→top: peridotite, gabbro, sheeted dykes, pillow lava, sediments', 'g011'),
            ('Hawasina placed below the ophiolite', 'Semail ophiolite (with metamorphic sole) sits ON Hawasina', 'g011'),
            ('asthenosphere "occurs only near subduction zones"', 'permits plate motion', 'g183'), ('deep (>100 km) quakes → divergent', 'convergent (subduction)', 'g182')]) + '</table>')
    B.append('<h2>7) الأولويات — توقّع تحليلي (ليس تكرارًا مؤكدًا)</h2><div class="note">هذا القسم <b>استنتاج</b> مبني على الأرقام أعلاه، وليس معرفة بالاختبار القادم. رتّب مذاكرتك هكذا، لكن لا تُهمل أي موضوع.</div><ol>' + ''.join(f'<li>{x}</li>' for x in [
        'أعلى عائد: الأقسام غير الموضوعية (Q4–Q10 = 57% من درجات ورقة الفاينل المكتوبة): مقطع جيولوجي وأعمار، منحنى عمر النصف، رسم P/S، دورة الصخور، جدول الصهارة، جدول الحبيبات، رسم الصدوع والطيات، عمود عُمان.',
        'الأكثر تكرارًا في كل الأوراق: ' + '، '.join(f'T{t} ({pct(occ_t[t], TOT)}%)' for t in sorted(TOPICS, key=lambda t: -occ_t[t])[:5]) + '. وفي أوراق الفاينل وحدها: ' + '، '.join(f'T{t} ({pct(fin_t[t], FIN_TOT)}%)' for t in sorted(TOPICS, key=lambda t: -fin_t[t])[:5]) + '. أي أن التأريخ وعُمان والرسوبية أثقل وزنًا في الفاينل منها في الكويزات.',
        'عُمان T14: عدد عائلاتها قليل، لكن الفاينل المكتوب خصّص لها سؤالًا كاملًا بـ 10 درجات (g011)، وفاينل 2020 أعاد أسئلتها مرتين بصيغ مختلفة.',
        'الحسابات (حركة الصفيحة، عمر النصف، المساحة) تتكرر بأرقام جديدة: احفظ الطريقة وليس الرقم.',
        'عبارات T/F: ابحث عن الكلمة المبدّلة: always، all، youngest، atmosphere، seismogram، island arc.'
    ]) + '</ol><div class="ok">ابدأ الآن بالملف <b>02</b> (أولوية A)، ثم الخطة <b>07</b>.</div>')
    render('01_EXAM_INTELLIGENCE_REPORT', ''.join(B), 'Exam Intelligence Report')

# ---------- 02 high priority ----------
def r02():
    B = ['<div class="cover"><h1>02 — الأسئلة ذات الأولوية العالية</h1><div class="sub">مرتّبة حسب التكرار الفعلي في الأوراق السابقة. لكل سؤال: الصيغة الأصلية، والإجابة، والشرح، والفخ، وكل الصيغ مع الصفحات.</div>'
         '<div class="note">طريقة الاستخدام: اقرأ السؤال الأصلي، وغطِّ الإجابة، وأجب بصوت أو كتابة، ثم قارن. أعد الأسئلة التي أخطأت فيها بعد ساعة ثم بعد يوم.</div></div>']
    for tier, title in (('A', 'أولوية A — أعلى 30 (ابدأ هنا)'), ('B', 'أولوية B — التالية 40')):
        B.append(f'<h2>{title}</h2>')
        for f in RANK:
            if f['tier'] == tier: B.append(f'<div style="font-family:Inter;font-weight:700;color:#0e5a57">#{f["rank"]}</div>' + fam_card(f, limit=5))
    B.append('<h2>أولوية C — قائمة سريعة (موجودة كاملة في الملف 03)</h2><table><tr><th>#</th><th>المعرّف</th><th>المفهوم</th><th>الإجابة</th></tr>' + ''.join(
        f'<tr><td>{f["rank"]}</td><td class="en">{f["id"]}</td><td class="en">{e(f["concept"])}</td><td class="en">{e(f["answer"])}</td></tr>' for f in RANK if f['tier'] == 'C') + '</table>')
    render('02_HIGH_PRIORITY_QUESTIONS', ''.join(B), 'High Priority Questions')

# ---------- 03 bank ----------
CAT = [('مكرر جدًا (4+ مصادر)', lambda f: f['nsrc'] >= 4), ('مكرر بصيغ مختلفة (2–3 مصادر)', lambda f: 2 <= f['nsrc'] <= 3),
       ('ظهور واحد مهم', lambda f: f['nsrc'] == 1)]
def r03():
    B = ['<div class="cover"><h1>03 — بنك الأسئلة الكامل</h1><div class="sub">كل الأسئلة المستخرجة، مرتبة حسب الموضوع، ثم حسب عائلة السؤال. الأسئلة المتشابهة لم تُحذف: كل صيغة مكتوبة مع صفحتها ومصدرها.</div>'
         f'<div class="small">{len(FAM)} عائلة · {TOT} ظهور · gNNN = رقم الصفحة في الملفات الخمسة مجتمعة (الملف 1 = g001–g065، الملف 2 = g066–g130، الملف 3 = g131–g195، الملف 4 = g196–g228، الملف 5 = g229–g260)</div></div>']
    B.append('<h3>تصنيفات البنك</h3><table><tr><th>التصنيف</th><th>عدد العائلات</th></tr>' + ''.join(f'<tr><td>{n}</td><td>{sum(1 for f in FAM if c(f))}</td></tr>' for n, c in CAT) +
             ''.join(f'<tr><td>{n}</td><td>{sum(1 for f in FAM if c(f))}</td></tr>' for n, c in [
                 ('فهم وتطبيق (حساب، رسم، تحليل)', lambda f: f['type'] in ('Calc', 'Diagram', 'Sketch')), ('يعتمد على صورة أو رسم', lambda f: f['image'] or f['type'] in ('Diagram', 'Sketch')),
                 ('مقارنة / تعريف', lambda f: f['type'] in ('Short',) or 'vs' in f['concept'].lower() or 'definition' in f['concept'].lower()), ('حفظ دقيق (Fill/T/F)', lambda f: f['type'] in ('Fill', 'T/F'))]) + '</table>')
    for t in TOPICS:
        fs = sorted([f for f in FAM if f['topic'] == t], key=lambda f: f['rank'])
        B.append(f'<h2 class="pb">T{t} — {TAR[t]} <span class="en" style="font-weight:400">· {TN[t]}</span> ({len(fs)} عائلة · {occ_t[t]} ظهور)</h2>')
        for f in fs: B.append(fam_card(f))
    render('03_COMPLETE_QUESTION_BANK', ''.join(B), 'Complete Question Bank')

# ---------- 04 images ----------
def r04():
    B = ['<div class="cover"><h1>04 — صور الأسئلة الأصلية</h1><div class="sub">قصّ حقيقي من صور الصفحات الأصلية، بلا فلاتر ولا تحسين ولا إعادة رسم. التعديل الوحيد تدوير 90° لخمس صور مصوّرة بالعرض (c17، c18، d04، d05، d06).</div>'
         '<div class="note">الكتابة اليدوية وعلامات ✓/✗ الظاهرة هي من أوراق الطلاب الأصلية. علامة المصحح مفيدة، لكن إجابة الطالب ليست بالضرورة صحيحة. الإجابة المعتمدة في الملفين 02 و03.</div></div>']
    D = {f['id']: f for f in FAM}
    for n, g, box, rot, fams, cap in CROPS:
        fn = f'{n}_g{g:03d}.png'
        ans = ''.join(f'<div class="small en"><b>{fid}</b>: {e(D[fid]["answer"])}</div>' for fid in fams if fid in D)
        B.append(f'<div class="card" style="break-inside:avoid"><b class="en">{n} · page g{g:03d} · {e(source_of(g))}</b><div class="en small">{e(cap)}{" · rotated 90° only" if rot else ""}</div>'
                 f'<img class="crop" src="data:image/png;base64,{base64.b64encode((OUT / "crops" / fn).read_bytes()).decode()}">{ans}</div>')
    render('04_ORIGINAL_QUESTION_IMAGES', ''.join(B), 'Original Question Images')

# ---------- 05 rapid revision ----------
CONF = [('focus ↔ epicenter', 'البؤرة داخل الأرض ↔ النقطة فوقها على السطح'), ('seismograph ↔ seismogram', 'الجهاز ↔ التسجيل'), ('magnitude ↔ intensity', 'طاقة (رقم واحد) ↔ ضرر (يختلف حسب المكان)'),
        ('10× amplitude ↔ ≈32× energy', 'لكل درجة ريختر'), ('P shadow 103–142° ↔ S shadow 103–180°', 'S لا تمر في السائل'), ('accretion ↔ differentiation', 'نمو بالتجمّع ↔ تطبّق حسب الكثافة'),
        ('lithosphere ↔ asthenosphere', 'صلب هش (قشرة + أعلى الوشاح) ↔ لدن ضعيف تتحرك عليه الصفائح'), ('continental ↔ oceanic crust', 'سميكة أقل كثافة granitic ↔ رقيقة أكثف basaltic'),
        ('divergent ↔ convergent ↔ transform', 'تُبنى ↔ تُهدم ↔ لا تُبنى ولا تُهدم'), ('subduction ↔ obduction', 'تحت ↔ فوق القارة (أفيوليت عُمان)'),
        ('anticline ↔ syncline', 'أقدم في المركز ↔ أحدث في المركز'), ('normal ↔ reverse/thrust', 'شد: hanging wall ينزل ↔ ضغط: يصعد'), ('plunging ↔ non-plunging', 'محور مائل ↔ أفقي'),
        ('aphanitic ↔ phaneritic ↔ porphyritic', 'ناعم سريع ↔ خشن بطيء ↔ مرحلتان (بطيء ثم سريع)'), ('diorite ↔ andesite', 'نفس التركيب: خشن جوفي ↔ ناعم بركاني'),
        ('dike ↔ sill', 'يقطع الطبقات ↔ موازٍ لها'), ('shield ↔ composite ↔ cinder', 'بازلتي لطيف ↔ andesitic حاد طبقات ↔ صغير فتاتي'), ('aa ↔ pahoehoe', 'خشن مسنن ↔ أملس حبلي'),
        ('sorting ↔ rounding ↔ sphericity', 'تشابه الحجم ↔ تآكل الحواف ↔ قرب الشكل من الكرة'), ('conglomerate ↔ breccia', 'مستدير ↔ زاوي'), ('clastic ↔ chemical ↔ biochemical', 'فتات ↔ ترسيب ↔ كائنات'),
        ('contact ↔ regional metamorphism', 'حرارة، hornfels غير متورق ↔ حرارة + ضغط موجّه، متورّق'), ('schistosity ↔ gneissic banding', 'mica مرئي ↔ أشرطة فاتحة وداكنة'),
        ('disconformity ↔ angular unconformity ↔ nonconformity', 'رسوبي متوازٍ ↔ مائل تحت أفقي ↔ ناري أو متحوّل تحت رسوبي'),
        ('relative ↔ absolute dating', 'ترتيب ↔ عمر بالأرقام (نظائر)'), ('alpha ↔ beta decay', 'Z−2، A−4 ↔ Z+1، A ثابت'), ('Hajar ↔ Hawasina', 'رصيف ضحل (A) ↔ مياه عميقة مزاحة (B)')]
def r05():
    B = ['<div class="cover"><h1>05 — المراجعة السريعة</h1><div class="sub">الحقائق التي اختُبرت فعلًا في الأوراق السابقة، مرتبة حسب الموضوع: المصطلح بالإنجليزي والشرح بالعربي. كل سطر مأخوذ من عائلة سؤال حقيقية.</div></div>',
         '<h2>أزواج يخلط بينها الطلاب (Easily confused)</h2><table><tr><th>English</th><th>الفرق</th></tr>' + ''.join(f'<tr><td class="en">{a}</td><td>{b}</td></tr>' for a, b in CONF) + '</table>']
    for t in TOPICS:
        fs = sorted([f for f in FAM if f['topic'] == t], key=lambda f: f['rank'])
        B.append(f'<h2>T{t} — {TAR[t]}</h2><table><tr><th style="width:30%">المفهوم / الإجابة</th><th>الشرح</th></tr>' + ''.join(
            f'<tr><td class="en"><b>{e(f["concept"])}</b><br>{e(f["answer"])}{" ⚠" if f["verify"] else ""}</td><td>{e(f["why"])}</td></tr>' for f in fs) + '</table>')
    B.append('<div class="small">⚠ = NEEDS VERIFICATION. راجعها مع ملاحظات الدكتورة أو الكتاب.</div>')
    render('05_RAPID_REVISION', ''.join(B), 'Rapid Revision')

# ---------- 06 mock ----------
SVG_DECAY = '<svg viewBox="0 0 360 200" width="330" style="direction:ltr;display:block;margin:6px auto"><line x1="40" y1="170" x2="340" y2="170" stroke="#000"/><line x1="40" y1="170" x2="40" y2="15" stroke="#000"/>' + \
    ''.join(f'<line x1="{40 + i * 50}" y1="170" x2="{40 + i * 50}" y2="175" stroke="#000"/><text x="{40 + i * 50}" y="188" font-size="10" text-anchor="middle">{i * 1.5:g}</text>' for i in range(7)) + \
    '<text x="190" y="199" font-size="10" text-anchor="middle">Age (millions of years)</text><text x="12" y="95" font-size="10" transform="rotate(-90 12 95)" text-anchor="middle">% parent</text>' + \
    '<text x="34" y="24" font-size="9" text-anchor="end">100</text><text x="34" y="97" font-size="9" text-anchor="end">50</text><line x1="40" y1="95" x2="44" y2="95" stroke="#000"/>' + \
    '<path d="' + 'M' + ' L'.join(f'{40 + x * 50 / 1.5:.1f},{170 - 150 * 0.5 ** (x / 1.5):.1f}' for x in [i / 10 for i in range(0, 91)]) + '" fill="none" stroke="#0e5a57" stroke-width="2"/></svg>'
SVG_XS = '''<svg viewBox="0 0 360 200" width="340" style="direction:ltr;display:block;margin:6px auto;font-family:Inter">
<rect x="40" y="20" width="260" height="25" fill="#f3efe2" stroke="#000"/><text x="305" y="37" font-size="11">P</text>
<path d="M40 45 Q120 52 170 45 T300 45 L300 70 L40 70 Z" fill="#e3ecf6" stroke="#000"/><text x="305" y="62" font-size="11">Q</text>
<rect x="40" y="70" width="260" height="25" fill="#dbe9d4" stroke="#000"/><text x="305" y="87" font-size="11">R</text>
<rect x="40" y="95" width="260" height="20" fill="#c4c4c4" stroke="#000"/><text x="150" y="109" font-size="9">lava flow 60 m.y.</text><text x="305" y="109" font-size="11">S</text>
<rect x="40" y="115" width="260" height="25" fill="#f6e3d6" stroke="#000"/><text x="305" y="132" font-size="11">T</text>
<rect x="40" y="140" width="260" height="25" fill="#e8dcf1" stroke="#000"/><text x="305" y="157" font-size="11">U</text>
<polygon points="95,165 110,165 125,70 110,70" fill="#555"/><text x="62" y="185" font-size="9">dike X 40 m.y.</text>
<polygon points="215,165 228,165 228,20 215,20" fill="#222"/><text x="200" y="185" font-size="9">dike Y 10 m.y.</text>
<text x="20" y="72" font-size="11" font-weight="bold">E</text></svg>'''
def r06():
    Q = ['<div class="cover"><h1>06 — اختبار فاينل تجريبي (Practice Mock)</h1><div class="sub">أسئلة <b>جديدة</b> كُتبت على نمط وصياغة أوراق SQU السابقة وتوزيع درجات ورقة الفاينل المكتوبة. <b>ليست أسئلة سابقة، وليست توقعًا مؤكدًا للاختبار.</b></div>'
         '<div class="note">الوقت المقترح: ساعتان. أجب على ورقة منفصلة، ثم صحّح من الملف <b>06_MOCK_FINAL_EXAM_KEY</b>.</div></div>']
    Q.append('<h2 dir="ltr" style="text-align:left">Q1. True (T) or False (F) <span class="en">(16 points)</span></h2><ol class="en">' + ''.join(f'<li>(&nbsp;&nbsp;&nbsp;) {e(s)}</li>' for s, _, _ in mock.TF) + '</ol>')
    Q.append('<h2 dir="ltr" style="text-align:left">Q2. Fill in the blanks <span class="en">(17 points)</span></h2><ol class="en">' + ''.join(f'<li>{e(s)}</li>' for s, _, _ in mock.FILL) + '</ol>')
    Q.append('<h2 dir="ltr" style="text-align:left">Q3. Select the BEST answer <span class="en">(20 points)</span></h2><ol class="en">' + ''.join(
        f'<li>{e(s)}<br>' + ' &nbsp; '.join(f'{"abcd"[i]}. {e(o)}' for i, o in enumerate(opts)) + '</li>' for s, opts, _, _ in mock.MCQ) + '</ol>')
    Q.append('<h2 dir="ltr" style="text-align:left">Q4. Short questions <span class="en">(17 points)</span></h2><div class="en"><b>4.A</b> Complete the table (9 points):<table><tr><th>Silica content</th><th>Magma type</th><th>Volcanic rock</th><th>Plutonic rock</th></tr><tr><td>&gt; 65%</td><td></td><td></td><td></td></tr><tr><td>45–55%</td><td></td><td></td><td></td></tr><tr><td>55–65%</td><td></td><td></td><td></td></tr></table>'
             '<b>4.B</b> Complete the table (8 points):<table><tr><th>Grain size (mm)</th><th>Sediment name</th><th>Sedimentary rock</th></tr><tr><td>0.004–0.062</td><td></td><td></td></tr><tr><td>&gt; 2 (rounded)</td><td></td><td></td></tr><tr><td>&lt; 1/256</td><td></td><td></td></tr><tr><td>1/16–2</td><td></td><td></td></tr></table></div>')
    Q.append('<h2 dir="ltr" style="text-align:left">Q5. Structures <span class="en">(11 points)</span></h2><ol class="en"><li>A series of folds has a crest-to-crest distance of 24 m and a vertical crest-to-trough height of 8 m. Give the wavelength and the amplitude. (2)</li>'
             '<li>Draw and label a normal fault and a reverse fault. Show hanging wall, footwall, fault plane and arrows. Name the force for each and the plate boundary where you expect it. (6)</li><li>Arrange from hardest to softest and name the two that a fingernail can scratch: Calcite, Talc, Quartz, Corundum, Gypsum, Fluorite. (3)</li></ol>')
    Q.append('<h2 dir="ltr" style="text-align:left">Q6. Earth\'s interior <span class="en">(7 points)</span></h2><div class="en">On a graph of P- and S-wave velocity against depth, name the layer or boundary at: (a) 0–100 km, (b) the low-velocity zone at 100–250 km, (c) 2,900 km where S-waves disappear, (d) 5,150 km where P-waves speed up. (4) &nbsp; Explain what the disappearance of S-waves tells us. (3)</div>')
    Q.append('<h2 dir="ltr" style="text-align:left">Q7. Geological time <span class="en">(6 points)</span></h2>' + SVG_XS + '<ol class="en"><li>Layer T is older / younger than ___ m.y. (1)</li><li>What can you say about the ages of layers P and Q? (2)</li><li>Layer R is: a. older than 60 m.y. b. between 40 and 60 m.y. c. between 10 and 40 m.y. d. less than 10 m.y. (1)</li><li>Surface E is an erosion surface between parallel sedimentary beds. What type of unconformity is it? (2)</li></ol>')
    Q.append('<h2 dir="ltr" style="text-align:left">Q8. Match List A with List B <span class="en">(8 points)</span></h2><table class="en"><tr><th>List A</th><th>List B</th></tr>' + ''.join(
        f'<tr><td>{i + 1}. {e(a)}</td><td>{"abcdefghij"[i]}. {e(b)}</td></tr>' for i, (a, b) in enumerate(zip(mock.MATCH_A + ['', ''], mock.MATCH_B))) + '</table>')
    Q.append('<h2 dir="ltr" style="text-align:left">Q9. Thinking questions <span class="en">(14 points)</span></h2><ol class="en"><li>Define metamorphic foliation and explain how it develops. (4)</li><li>Name the two groups of planets and give two reasons for the grouping. (4)</li><li>Use the graph: (a) what is the half-life? (b) the age of a sample after three half-lives? (c) one sentence on how parent and daughter atoms change with time. (6)</li></ol>' + SVG_DECAY)
    Q.append('<h2 dir="ltr" style="text-align:left">Q10. Geology of Oman <span class="en">(10 points)</span></h2><ol class="en"><li>Supersequence C: ______ ; Supersequence B: ______ + metamorphic sole + ______ ; Supersequence A: ______ (upper) over ______ (lower). (4)</li><li>List the Semail ophiolite rocks from bottom to top. (3)</li><li>Draw pillow lavas and explain why they show the way up. (3)</li></ol>')
    render('06_MOCK_FINAL_EXAM', ''.join(Q), 'Mock Final Exam')
    D = {f['id']: f for f in FAM}
    ref = lambda fid: f' <span class="small">[{fid}: g' + ', g'.join(f'{p:03d}' for p in D[fid]['pages'][:4]) + ']</span>' if fid in D else ''
    K = ['<h1>06 — مفتاح الاختبار التجريبي</h1><div class="sub">بعد كل إجابة: رمز عائلة السؤال الأصلي وصفحاته، لتراجع الأصل.</div>']
    K.append('<h2 dir="ltr" style="text-align:left">Q1</h2><ol class="en">' + ''.join(f'<li><b>{a}</b>{ref(fid)}</li>' for _, a, fid in mock.TF) + '</ol>')
    K.append('<h2 dir="ltr" style="text-align:left">Q2</h2><ol class="en">' + ''.join(f'<li><b>{e(a)}</b>{ref(fid)}</li>' for _, a, fid in mock.FILL) + '</ol>')
    K.append('<h2 dir="ltr" style="text-align:left">Q3</h2><ol class="en">' + ''.join(f'<li><b>{a}</b> — {e(o["abcd".index(a)])}{ref(fid)}</li>' for _, o, a, fid in mock.MCQ) + '</ol>')
    K.append('<h2 dir="ltr" style="text-align:left">Q4</h2><div class="en">4.A &gt;65% felsic (granitic/rhyolitic): rhyolite / granite · 45–55% mafic (basaltic): basalt / gabbro · 55–65% intermediate (andesitic): andesite / diorite.' + ref('T7-02') +
             '<br>4.B 0.004–0.062 silt → siltstone · &gt;2 rounded gravel → conglomerate · &lt;1/256 clay → shale (claystone) · 1/16–2 sand → sandstone.' + ref('T9-02') + '</div>')
    K.append('<h2 dir="ltr" style="text-align:left">Q5</h2><div class="en">1) wavelength = 24 m; amplitude = 8/2 = 4 m.' + ref('T4-13') + '<br>2) Normal: hanging wall DOWN, tension, divergent. Reverse: hanging wall UP, compression, convergent.' + ref('T4-01') +
             '<br>3) Corundum > Quartz > Fluorite > Calcite > Gypsum > Talc; fingernail scratches talc and gypsum.' + ref('T6-07') + '</div>')
    K.append('<h2 dir="ltr" style="text-align:left">Q6</h2><div class="en">(a) lithosphere (b) asthenosphere (c) core–mantle boundary / outer core (Gutenberg) (d) inner core (Lehmann). S-waves cannot travel through liquids, so the outer core is liquid.' + ref('T5-12') + ref('T5-05') + '</div>')
    K.append('<h2 dir="ltr" style="text-align:left">Q7</h2><div class="en">1) T is older than 60 m.y. (it lies below the 60 m.y. lava flow S). 2) P and Q are younger than 40 m.y. (above surface E, which truncates dike X) and older than 10 m.y. (cut by dike Y). 3) b, between 40 and 60 m.y. (above the lava, cut by dike X). 4) Disconformity.' + ref('T12-05') + ref('T12-06') + '</div>')
    K.append('<h2 dir="ltr" style="text-align:left">Q8</h2><ol class="en">' + ''.join(f'<li>{e(a)} → {"abcdefghij"[mock.MATCH_B.index(mock.MATCH_KEY[a])]}. {e(mock.MATCH_KEY[a])}</li>' for a in mock.MATCH_A) + '</ol>')
    K.append('<h2 dir="ltr" style="text-align:left">Q9</h2><div class="en">1) Foliation = parallel (planar) alignment of platy minerals (micas) or banding, formed by recrystallization and rotation of minerals under differential (directed) stress during metamorphism.' + ref('T10-04') +
             '<br>2) Terrestrial (inner): Mercury, Venus, Earth, Mars: small, rocky, dense. Jovian (outer): Jupiter, Saturn, Uranus, Neptune: large, gaseous/icy, low density.' + ref('T1-04') +
             '<br>3) (a) 1.5 m.y. (b) 3 × 1.5 = 4.5 m.y. (c) parent atoms decrease by half each half-life while daughter atoms increase (parent + daughter = constant).' + ref('T13-02') + '</div>')
    K.append('<h2 dir="ltr" style="text-align:left">Q10</h2><div class="en">1) C = Tertiary; B = Hawasina + metamorphic sole + Semail ophiolite (on top); A = Hajar Supergroup over pre-Permian basement (Huqf/Haima). ⚠ NEEDS VERIFICATION of the exact names your course uses.' + ref('T14-01') +
             '<br>2) peridotite (harzburgite) → layered gabbro → sheeted dykes → pillow lavas → pelagic sediments (chert).' + ref('T14-04') + '<br>3) Convex rounded tops, with flat or cusped bases that sag into the pillows below, so the tops point up.' + ref('T14-05') + '</div>')
    render('06_MOCK_FINAL_EXAM_KEY', ''.join(K), 'Mock Final Exam — Key')

# ---------- 07 plan ----------
def r07():
    A = [f for f in RANK if f['tier'] == 'A']
    byt = collections.defaultdict(list)
    for f in A: byt[f['topic']].append(f['id'])
    S = [('اليوم 1 — مساء الخميس 31 ديسمبر', [
            ('30 دقيقة', 'اقرأ الملف 01 (الأقسام 2، 4، 6 فقط) لتعرف أين تُخسر الدرجات.'),
            ('90 دقيقة', 'الملف 02، أولوية A من #1 إلى #15: غطِّ الإجابة وأجب، وعلّم كل خطأ.'),
            ('15 دقيقة', 'استراحة مشي بعيدًا عن الشاشة.'),
            ('90 دقيقة', 'الملف 02، أولوية A من #16 إلى #30، ثم أعد الأسئلة المعلّمة فقط.'),
            ('30 دقيقة', 'الملف 04 بالترتيب c01 إلى c12 (الفاينل المكتوب): حلّ كل صورة شفهيًا.'),
            ('قبل النوم 15 دقيقة', 'الملف 05: جدول «الأزواج المتشابهة» فقط. النوم يثبّت الذاكرة، فنم 7 ساعات على الأقل.')]),
         ('اليوم 2 — الجمعة 1 يناير', [
            ('صباحًا 20 دقيقة', 'استرجاع من الذاكرة: اكتب على ورقة كل ما تذكره من أمس، ثم قارن بالملف 02.'),
            ('2 ساعة', 'أسئلة الرسم والجداول والحساب (أقسام Q4–Q10 = 57% من درجات الفاينل المكتوب): c09 مقطع الأعمار، c11 منحنى التحلل، c08 رسم P/S، c06 الجداول، c07 الطيات والصلادة، c12 عمود عُمان، c14 nomogram. حل كل واحد على ورقة.'),
            ('90 دقيقة', 'الملف 02، أولوية B (40 سؤالًا) بسرعة: سؤال في الدقيقة، وعلّم الأخطاء.'),
            ('استراحة 45 دقيقة', 'غداء وراحة بلا مذاكرة.'),
            ('2 ساعة', 'الملف 06 (الاختبار التجريبي) بتوقيت حقيقي وبلا مساعدة. صحّح من المفتاح، وارجع لصفحات الأصل لكل خطأ.'),
            ('90 دقيقة', 'الملف 03: افتح موضوعات أخطائك فقط، واقرأ الصيغ المختلفة لنفس السؤال حتى لا تخدعك صيغة جديدة.'),
            ('مساءً 60 دقيقة', 'أعد كل أخطاء اليوم + PRINT/1_QUESTIONS_BOOKLET لموضوعات T12 و T13 و T14.'),
            ('قبل النوم', 'الملف 05 كاملًا قراءة سريعة (30 دقيقة) ثم نوم مبكر.')]),
         ('اليوم 3 — السبت 2 يناير (الاختبار 3:00 م)', [
            ('8:00–9:30', 'استرجاع: أعد الأخطاء المعلّمة فقط من الملفين 02 و06.'),
            ('9:30–11:00', 'الحسابات بأرقام جديدة: حركة الصفيحة، عمر النصف، النسبة 1:7، المساحة. اكتب القانون أولًا ثم احسب.'),
            ('11:00–12:00', 'الملف 05: «الأزواج المتشابهة» + عُمان + ترتيب الأزمنة.'),
            ('12:00–13:30', 'غداء خفيف وراحة. لا مذاكرة جديدة.'),
            ('13:30–14:15', 'نظرة أخيرة على الصور c01–c12 فقط.'),
            ('14:30', 'توجه للقاعة (E13/E14/E16/E6/E7/E8/E9). في الاختبار: ابدأ بالأسئلة التي تعرفها، وفي T/F ابحث عن الكلمة المبدّلة، وفي Select more اختر كل الصحيح.')])]
    B = ['<div class="cover"><h1>07 — خطة 48 ساعة</h1><div class="sub">خطة واقعية حتى اختبار السبت 2 يناير الساعة 3:00 م. مبنية على: استرجاع نشط، وتكرار متباعد، وأسئلة الرسم أولًا لأنها تحمل أكبر درجات، ونوم كافٍ.</div></div>']
    for d, rows in S:
        B.append(f'<h2>{d}</h2><table><tr><th style="width:22%">الوقت</th><th>المهمة</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows) + '</table>')
    B.append('<h2>عائلات أولوية A حسب الموضوع</h2><table><tr><th>الموضوع</th><th>العائلات</th></tr>' + ''.join(
        f'<tr><td>T{t} {TAR[t]}</td><td class="en">{", ".join(byt[t])}</td></tr>' for t in TOPICS if byt[t]) + '</table>')
    B.append('<div class="note">إن ضاق الوقت: احذف أولوية B، ولا تحذف أسئلة الرسم ولا الاختبار التجريبي ولا النوم.</div><div class="small">الموارد السابقة (Mock 03، TOPIC_PACKS، PRINT) تبقى احتياطية لمن ينهي الخطة مبكرًا.</div>')
    render('07_48_HOUR_STUDY_PLAN', ''.join(B), '48-Hour Study Plan')

def export():
    keep = ['id', 'topic', 'type', 'answer', 'why', 'trap', 'verify', 'concept', 'pages', 'srcs', 'occ', 'nsrc', 'fin', 'score', 'rank', 'tier']
    data = [dict({k: f[k] for k in keep}, variants=[{'page': p, 'source': source_of(p), 'text': t} for p, t in f['variants']]) for f in RANK]
    (OUT / 'question_families.json').write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
    return dict(fam=len(FAM), occ=TOT, n3=sum(1 for f in FAM if f['nsrc'] >= 3), fin=sum(1 for f in FAM if f['fin']), nv=sum(1 for f in FAM if f['verify']),
                topics={f'T{t}': [occ_t[t], pct(occ_t[t], TOT), fin_t[t], pct(fin_t[t], FIN_TOT)] for t in TOPICS}, types=dict(typ), top20=[(f['id'], f['concept'], f['nsrc'], f['occ']) for f in RANK[:20]])

if __name__ == '__main__':
    which = sys.argv[1:] or ['01', '02', '03', '04', '05', '06', '07']
    for w in which: globals()['r' + w]()
    print(json.dumps(export(), ensure_ascii=False))
