# 08 — Smart priority revision: one file, ordered by evidence-based priority.
import sys, pathlib, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_pack as bp
from build_pack import FAM, RANK, TOPICS, TN, TAR, occ_t, fin_t, TOT, FIN_TOT, pct, e, CONF, CROP_OF

# topic priority = 60% final-paper share + 40% all-paper share
TP = {t: round(0.6 * pct(fin_t[t], FIN_TOT) + 0.4 * pct(occ_t[t], TOT), 1) for t in TOPICS}
ORDER = sorted(TOPICS, key=lambda t: -TP[t])
LVL = lambda t: '🔴' if TP[t] >= 9 else ('🟠' if TP[t] >= 5.5 else '🟢')
ICON = {'A': '🔴', 'B': '🟠', 'C': '🟢'}
EXTRA = '''.big{font-size:12.2px}.fx{direction:ltr;text-align:left;font-family:Inter;background:#f3f7f6;border:1px dashed #9cc3bd;border-radius:7px;padding:6px 9px;margin:4px 0}
.mn{background:#eef0fb;border-right:4px solid #5b63c9;padding:5px 9px;border-radius:6px;margin:6px 0}.self td:last-child{color:#fff}.self td:last-child:hover{color:#000}
.chk{font-size:13px}.two{columns:2;column-gap:14px}.two .card{break-inside:avoid}'''
bp.CSS += EXTRA

def short(f): return f'<span class="en">{e(f["answer"])}</span>'

def build():
    B = [f'''<div class="cover"><h1>08 — ملف المراجعة الشامل بالأولوية</h1>
<div class="sub">كل المنهج في ملف واحد، مرتّب حسب الأهمية الفعلية في 260 صفحة من اختبارات SQU السابقة. الأهم أولًا، وكل معلومة مأخوذة من سؤال حقيقي.</div>
<div class="ok big"><b>طريقة الاستخدام (3 لفّات):</b><br>🔴 <b>اللفة 1:</b> كل ما عليه 🔴 فقط (أولوية A + الحسابات + الرسومات). إن لم تنهِ غيرها، فهي الأهم.<br>
🟠 <b>اللفة 2:</b> أضف 🟠.<br>🟢 <b>اللفة 3:</b> أضف 🟢 إن بقي وقت.<br>في كل موضوع: اقرأ، ثم غطِّ عمود الإجابة في «اختبر نفسك» وأجب من ذاكرتك.</div>
<div class="note">أولوية الموضوع = 60% من وزنه في أوراق الفاينل + 40% من وزنه في كل الأوراق. هذا ترتيب مذاكرة مبني على التكرار الفعلي، وليس توقعًا مؤكدًا للأسئلة.</div></div>''']
    # topic ranking table
    B.append('<h2>ترتيب الموضوعات حسب الأولوية</h2><table><tr><th>#</th><th>الموضوع</th><th>نسبته في الفاينل</th><th>نسبته في كل الأوراق</th><th>الأولوية</th></tr>' + ''.join(
        f'<tr><td>{i}</td><td>{LVL(t)} T{t} {TAR[t]} <span class="small en">{TN[t]}</span></td><td>{pct(fin_t[t], FIN_TOT)}%</td><td>{pct(occ_t[t], TOT)}%</td><td><span class="bar" style="width:{TP[t] * 7:.0f}px"></span> {TP[t]}</td></tr>'
        for i, t in enumerate(ORDER, 1)) + '</table>')
    # top 30 one page
    B.append('<h2>🔴 الصفحة الذهبية: أهم 30 معلومة (الأكثر تكرارًا)</h2><table><tr><th>#</th><th>المفهوم</th><th>الإجابة التي تأتي في الاختبار</th></tr>' + ''.join(
        f'<tr><td>{f["rank"]}</td><td class="en"><b>{e(f["concept"])}</b> <span class="small">T{f["topic"]} · {f["nsrc"]} مصادر</span></td><td>{short(f)}{" ⚠" if f["verify"] else ""}</td></tr>' for f in RANK[:30]) + '</table>')
    # calculations
    B.append('''<h2>🔴 ورقة الحسابات (تتكرر بأرقام جديدة كل مرة)</h2>
<div class="card"><b>1) حركة الصفيحة في عمرك</b> <span class="pg">g027 g073 g093 g217 g219 g225 g256</span>
<div class="fx">distance (m) = years × rate (inch/yr) × 2.54 ÷ 100</div><div class="fx">85 × 2 = 170 in → ×2.54 = 431.8 cm → 4.3 m &nbsp;|&nbsp; 82 × 4.7 → 9.79 m &nbsp;|&nbsp; 88 × 4.4 → 9.83 m &nbsp;|&nbsp; 64 × 3.6 → 5.85 m</div></div>
<div class="card"><b>2) عمر النصف</b> <span class="pg">g003 g006 g011 g013 g018 g084 g092 g195 g255</span>
<div class="fx">remaining parent = (1/2)^n &nbsp;→&nbsp; 1 HL 50% · 2 HL 25% · 3 HL 12.5% · 4 HL 6.25% · 5 HL 3.125%<br>age = n × half-life</div>
<div class="fx">parent : daughter = 1 : 7 → parent = 1/8 → n = 3 &nbsp;|&nbsp; 1 : 3 → 1/4 → n = 2 &nbsp;|&nbsp; 1 : 15 → 1/16 → n = 4</div>
<div class="fx">50,000-yr HL, 200,000 yr → n = 4 → 1/16 left &nbsp;|&nbsp; 10,000-yr HL, 12.5% left → 30,000 yr &nbsp;|&nbsp; C-14 (5730) 12.5% → 17,190 yr<br>1000 atoms, HL 50 yr, after 200 yr → n = 4 → 62.5 ≈ 62 atoms</div>
<div class="small">⚠ النسبة 1:7 تعني أن 1/8 باقٍ، وليس 1/7. احسب n أولًا ثم اضرب في عمر النصف.</div></div>
<div class="card"><b>3) مساحة انتشار قاع المحيط</b> <span class="pg">g035</span><div class="fx">area = spreading rate × time (× ridge length) → 9.4 km/yr × 6.6 yr ≈ 62 km² (option d)</div></div>
<div class="card"><b>4) ريختر</b> <span class="pg">g059 g067 g160 g170 g183 g223</span><div class="fx">+1 magnitude = 10× amplitude = ≈32× energy &nbsp;|&nbsp; +2 = 100× amplitude, ≈1000× energy<br>Nomogram: straight line from distance (or S–P) to amplitude, then read M on the middle scale → 100 km & 1 mm ≈ M 3</div></div>
<div class="card"><b>5) المسافة إلى المركز السطحي</b> <span class="pg">g182 g200</span><div class="fx">S–P time difference ↑ → distance ↑ ; distance = Δt × (Vp·Vs)/(Vp − Vs) ; three stations → triangulation</div></div>
<div class="card"><b>6) الطيات</b> <span class="pg">g007</span><div class="fx">wavelength = crest → crest ; amplitude = ½ (crest → trough height)</div></div>''')
    # diagrams
    B.append('''<h2>🔴 الرسومات: ماذا ترسم وبماذا تسمّي</h2><div class="two">''' + ''.join(f'<div class="card"><b>{a}</b><div>{b}</div><div class="pg">{c}</div></div>' for a, b, c in [
        ('Normal fault', 'شد (tension). الـ hanging wall ينزل. سهمان متعاكسان. يوجد في الحد المتباعد (divergent).', 'g180 g193 g198 g008'),
        ('Reverse / thrust fault', 'ضغط (compression). الـ hanging wall يصعد. يوجد في الحد المتقارب. الـ thrust يضع صخورًا أقدم فوق أحدث.', 'g180 g198 g083 g009'),
        ('Graben / Horst', 'Graben كتلة هابطة بين صدعين عاديين، و horst كتلة مرتفعة.', 'g180 g193 g158'),
        ('Dextral fault', 'strike-slip: الكتلة المقابلة تتحرك لليمين (ارسم المنظر من فوق).', 'g180'),
        ('Anticline / Syncline', 'Anticline محدب، أقدم الصخور في مركزه. Syncline مقعر، أحدثها في مركزه. سمِّ: limbs، hinge، axial plane.', 'g033 g195 g204 g180'),
        ('Overfold (overturned)', 'axial plane مائل جدًا، والجناحان يميلان في نفس الاتجاه، وأحدهما تجاوز الوضع الرأسي.', 'g198 g217 g222 g227'),
        ('Angular unconformity / Nonconformity / Disconformity', 'طبقات مائلة تحت أفقية / صخر ناري أو متحول تحت رسوبي / سطح تعرية بين طبقات متوازية.', 'g198 g221 g180'),
        ('Pillow lava way-up', 'سطح علوي محدّب مستدير، وقاعدة مدبّبة تملأ الفراغ بين الوسائد التي تحتها.', 'g011'),
        ('Ophiolite column (bottom → top)', 'peridotite ← Moho ← layered gabbro ← sheeted dykes ← pillow lava ← chert/sediments.', 'g011'),
        ('Oman supersequences', 'C = Tertiary ؛ B = Hawasina + metamorphic sole + Semail ophiolite (فوق) ؛ A = Hajar Supergroup فوق صخور ما قبل البرمي.', 'g011 g076 g136 g258'),
        ('Rock cycle', 'Igneous ← (uplift, weathering & erosion, deposition) ← sediments ← (burial & lithification) ← sedimentary ← (heat & pressure) ← metamorphic ← (melting) ← magma ← (cooling & crystallization).', 'g164 g165 g196'),
        ('P/S velocity–depth graph', 'lithosphere ثم asthenosphere (منطقة سرعة منخفضة) ثم mantle. عند 2900 km تختفي S (لب خارجي سائل). عند 5150 km تزيد سرعة P (لب داخلي صلب).', 'g008'),
        ('Decay curve', 'اقرأ الزمن عند 50% فهذا عمر النصف. العمر بعد n عمر = n × HL.', 'g010 g011'),
        ('Cross-section ages', 'الجسم الذي يقطع طبقة أحدث منها (cross-cutting). ما فوق سطح التعرية أحدث مما قطعه هذا السطح. اللابة: الطبقة تحتها أقدم منها.', 'g009 g004'),
        ('Solar system', 'Mercury، Venus، Earth، Mars: كواكب داخلية صخرية صغيرة كثيفة. Jupiter، Saturn، Uranus، Neptune: خارجية غازية كبيرة. Pluto ليس كوكبًا.', 'g010')]) + '</div>')
    # mnemonics
    B.append('<h2>🧠 حيل للحفظ</h2>' + ''.join(f'<div class="mn">{x}</div>' for x in [
        '<b>Mohs 1→10</b>: Talc، Gypsum، Calcite، Fluorite، Apatite، Orthoclase، Quartz، Topaz، Corundum، Diamond. جملة للحفظ: <span class="en">"Tall Girls Can Flirt And Other Queer Things Can Do"</span>. الظفر 2.5، والزجاج 5.5.',
        '<b>الزمن من الأقدم</b>: Pre → Paleo → Meso → Ceno (قديم ← متوسط ← حديث). العصور: Triassic ← Jurassic ← Cretaceous ← Tertiary ← Quaternary. الإنسان في Pleistocene.',
        '<b>درجة التحول من الأدنى</b>: Slate ← Phyllite ← Schist ← Gneiss. جملة للحفظ: <span class="en">"Some People Should Graduate"</span>.',
        '<b>Bowen</b>: الأول (حرارة عالية): Olivine، ومعه Ca-plagioclase. الأخير: K-feldspar، Muscovite، Quartz. أول ما يتبلور = أول ما يتجوّى.',
        '<b>اللزوجة</b>: سيليكا أكثر ← أكثر لزوجة ← ثورة انفجارية. ترتيب اللزوجة: Rhyolite > Andesite > Basalt.',
        '<b>الأفيوليت من الأسفل</b>: <span class="en">P-G-S-P-S</span> = Peridotite، Gabbro، Sheeted dykes، Pillows، Sediments.',
        '<b>منطقة الظل</b>: P من 103° إلى 142°، و S من 103° إلى 180°. S «تخاف من السائل».'
    ]))
    # topics
    for i, t in enumerate(ORDER, 1):
        fs = sorted([f for f in FAM if f['topic'] == t], key=lambda f: f['rank'])
        B.append(f'<h2 class="pb">{LVL(t)} {i}. T{t} — {TAR[t]} <span class="en" style="font-weight:400">· {TN[t]}</span></h2>'
                 f'<div class="small">الفاينل {pct(fin_t[t], FIN_TOT)}% · كل الأوراق {pct(occ_t[t], TOT)}% · {len(fs)} عائلة أسئلة</div>')
        for tier in 'ABC':
            ft = [f for f in fs if f['tier'] == tier]
            if not ft: continue
            B.append(f'<h3>{ICON[tier]} أولوية {tier}</h3>' + ''.join(
                f'<div class="card"><b class="en">{e(f["concept"])}</b> <span class="small">#{f["rank"]} · {f["nsrc"]} مصادر{" · فاينل" if f["fin"] else ""}</span>'
                f'{" <span class=tag nv>NEEDS VERIFICATION</span>" if f["verify"] else ""}<div class="ans"><b>الجواب:</b> {short(f)}</div><div class="ans">{e(f["why"])}</div>'
                + (f'<div class="ans"><b>⚠️</b> {e(f["trap"])}</div>' if f['trap'] else '') + f'<div class="pg">{bp.pages_str(f)}</div></div>' for f in ft))
        B.append('<h3>✍️ اختبر نفسك (غطِّ عمود الإجابة)</h3><table class="self"><tr><th style="width:62%">السؤال الأصلي</th><th>الإجابة</th></tr>' + ''.join(
            f'<tr><td class="en">{e(f["variants"][0][1][:230])} <span class="pg">g{f["variants"][0][0]:03d}</span></td><td class="en" style="color:#1d2726">{e(f["answer"][:140])}</td></tr>' for f in fs[:6]) + '</table>')
    B.append('<h2>🔄 أزواج يخلط بينها الطلاب</h2><table><tr><th>English</th><th>الفرق</th></tr>' + ''.join(f'<tr><td class="en">{a}</td><td>{b}</td></tr>' for a, b in CONF) + '</table>')
    B.append('<h2>🎯 كيف تجيب على كل نوع سؤال</h2><table><tr><th>النوع</th><th>الاستراتيجية</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in [
        ('T/F', 'ابحث عن الكلمة المبدّلة أو المطلقة: always، all، only، youngest، atmosphere، seismogram، island arc. نصف جملة صحيح ونصفها خاطئ = False.'),
        ('Select one or more', 'قيّم كل خيار وحده (صح أو خطأ)، واختر كل الصحيح. الخيارات تتكرر بترتيب مختلف.'),
        ('NOT / EXCEPT', 'ضع خطًا تحت NOT، ثم ابحث عن الخيار «الغريب»، مثل: النتيجة وليست السبب، أو كبريتات وليست سيليكات.'),
        ('None of the above', 'إن كان الجواب الصحيح علميًا غير موجود (مثل aa lava)، فاختر None.'),
        ('Fill', 'اكتب المصطلح الإنجليزي الدقيق: sorting وليس sphericity، focus وليس epicenter.'),
        ('حساب', 'اكتب القانون، ثم حوّل الوحدات (inch → cm → m)، ثم احسب، ثم ضع الوحدة.'),
        ('رسم', 'ارسم بالمسطرة وسمِّ كل شيء وضع أسهم الحركة، واكتب نوع القوة ونوع الحد.'),
        ('مطابقة', 'ابدأ بالأزواج الأكيدة، ثم بالاستبعاد. انتبه لخيار None of the above.'),
        ('توزيع الوقت', 'الموضوعي سريعًا في نصف الوقت تقريبًا، ثم الرسومات والجداول، ثم راجع T/F.')]) + '</table>')
    B.append('<h2>✅ قائمة التحقق قبل الاختبار</h2><div class="chk">' + ''.join(f'<div>☐ {x}</div>' for x in [
        'أحسب حركة الصفيحة وعمر النصف بأي أرقام', 'أرسم الصدوع الستة (normal، reverse، dextral، graben، anticline، overfold) مع التسميات',
        'أرتب: الأزمنة، درجة التحول، Mohs، Bowen، اللزوجة، الأفيوليت', 'أكمل عمود عُمان A/B/C وأشرح pillow lava',
        'أكمل جدول الصهارة (silica %، النوع، البركاني، الجوفي) وجدول الحبيبات', 'أقرأ رسم P/S ومنحنى التحلل والمقطع الجيولوجي',
        'أفرّق كل الأزواج المتشابهة في الجدول أعلاه', 'حللت الاختبار التجريبي 06 وصححته']) + '</div>')
    bp.render('08_SMART_PRIORITY_REVISION', ''.join(B), 'Smart Priority Revision')

if __name__ == '__main__':
    build(); print([(t, TP[t]) for t in ORDER])
