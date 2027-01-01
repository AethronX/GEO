# 15 — Smart study sheet for the Geology of Oman lecture (doctor's slides), tagged with how past exams asked each point.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_pack as bp
from build_draw import uri
IMG = bp.OUT / 'lecture_slides' / 'oman'
def im(k, mh='60mm'): return f'<img src="{uri(IMG / f"S{k}.png", 1000)}" style="width:100%;max-height:{mh};object-fit:contain;display:block;margin:2px auto;border:1px solid #cfd8d6">'
S, O = '<b>★</b>', '○'
bp.CSS += '''.t2{display:grid;grid-template-columns:1fr 1fr;gap:8px;align-items:start}.cap{font-size:9.5px;text-align:center;color:#555}
table.k td{vertical-align:top;font-size:11px}.ex{font-size:10px;color:#333;direction:ltr;text-align:left;font-family:Inter}.hot{border:2px solid #111;border-radius:8px;padding:5px 9px;margin:6px 0}
.big td{font-size:12px}.st td:nth-child(3){font-family:Inter;direction:ltr;text-align:left}.box{border:1.4px dashed #555;border-radius:8px;height:38mm}'''

def build():
    B = [f'''<div class="cover" style="padding:8px 12px"><h1 style="font-size:22px">15 — مذاكرة ذكية: جيولوجيا عُمان</h1>
<div class="sub">من محاضرة الدكتورة <span class="en">Geology of Oman</span> (87 شريحة) مختصرة في 4 صفحات. ⏱ حوالي 45 دقيقة.</div>
<div class="hot">{S} = جاء في الاختبارات السابقة · {O} = في المحاضرة فقط<br><b>وزنه:</b> Q10 في الفاينل المكتوب = <b>10 درجات</b> (العمود + عدم التوافق + الأفيوليت + رسم pillow lava)، وفي فاينل 2020 حوالي 8 أسئلة T/F و Fill و MCQ.<br>
✅ <b>تحققت من المحاضرة:</b> أسماء السلاسل A و B و C ونوع عدم التوافق صحيحة، فلم تعد NEEDS VERIFICATION.</div></div>''']
    # 1. column
    B.append(f'<h2>{S} 1. العمود الطبقي لعُمان (Q10.A = 4 درجات)</h2><div class="t2"><div>{im(43, "70mm")}<div class="cap">The tectono-stratigraphic column (slide)</div></div><div>'
             '<table class="k big"><tr><th>السلسلة</th><th>الوحدات (من الأعلى للأسفل)</th><th>العمر</th></tr>'
             '<tr><td><b>C</b></td><td><b class="en">Tertiary</b> (CT): حجر جيري بحري ضحل</td><td class="en">65–2 Ma</td></tr>'
             '<tr><td><b>B</b></td><td><b class="en">Ophiolite</b> (BO، صخور نارية)<br>↓ <b class="en">Metamorphic Sole</b><br>↓ <b class="en">Hawasina</b> (BH، رسوبية: sandstone + chert)</td><td class="en">270–90 Ma</td></tr>'
             '<tr><td><b>A</b></td><td><b class="en">Hajar Supergroup</b> (AC، carbonate: grey limestone)<br>↓ <b class="en">Pre-Permian</b> (APP، رسوبية + متحولة)<br>↓ <b class="en">Basement</b> (نارية ومتحولة: granite + gneiss)</td><td class="en">270–90 Ma<br>&gt;600 Ma<br>&gt;600 Ma</td></tr></table>'
             '<div class="ans en"><b>Q10.A answer:</b> B = <b>Ophiolite</b> / Metamorphic Sole / <b>Hawasina</b> · A = <b>Hajar Supergroup</b> / <b>Pre-Permian</b></div>'
             f'<div class="ex">{S} Final 2020 (T/F): “Supersequence A is composed of two major rock groups, one of them is the Hajar Supergroup” → <b>T</b></div></div></div>'
             '<table class="k"><tr><th>السلسلة</th><th>أين ومتى تكوّنت</th></tr>'
             '<tr><td><b>A<sub>PP</sub></b></td><td>القشرة القارية والرواسب فوقها <b>قبل انفتاح محيط Tethys</b></td></tr>'
             '<tr><td><b>A<sub>C</sub></b></td><td>نتيجة <b>انفتاح Tethys</b>: كربونات مياه ضحلة على <b>الرصيف العربي</b> (continental shelf)</td></tr>'
             '<tr><td><b>B</b></td><td><b>بعيدًا عن حافة القارة</b>: من المنحدر إلى قاع المحيط العميق (Hawasina) + الغلاف الصخري المحيطي لـ Tethys (Ophiolite)</td></tr>'
             '<tr><td><b>C</b></td><td><b>بعد إغلاق Tethys ووصول الأفيوليت</b>: حجر جيري بحري ضحل = Tertiary</td></tr></table>'
             '<div class="note">🔑 للحفظ: <b>A</b> = Arabia (صخور الرصيف العربي نفسه) · <b>B</b> = Brought (جاءت من المحيط ودُفعت فوق عُمان) · <b>C</b> = Cover (البحر غطى عُمان بعد ذلك). وترتيب B من الأعلى: <b>O</b>phiolite ← <b>S</b>ole ← <b>H</b>awasina.</div>')
    # 2. story
    B.append(f'<h2 class="pb">{S} 2. القصة: من Pangaea إلى أكبر أفيوليت في العالم</h2><div class="t2"><div>'
             '<table class="k"><tr><th>الزمن</th><th>ماذا حدث</th></tr>'
             '<tr><td class="en">≈200 Ma</td><td>بدأ <b>Pangaea</b> بالتفكك، وانفتح <b>محيط Tethys</b> ← ترسبت كربونات A<sub>C</sub> على الرصيف، وتكوّنت B في المنحدر والمحيط</td></tr>'
             '<tr><td class="en">≈100 Ma</td><td>تحرّك الصفيحة الأفريقية نحو الشمال أربك صفيحة Tethys</td></tr>'
             '<tr><td class="en">≈80 Ma</td><td><b>أُغلق Tethys</b>، ودُفع جزء من غلافه الصخري فوق القارة العربية (<b>obducted</b>) = <b>أكبر أفيوليت في العالم</b></td></tr>'
             '<tr><td class="en">65–2 Ma</td><td>غطى البحر عُمان ← حجر جيري Tertiary فيه أحافير <b class="en">nummulites</b> و <b class="en">assilina</b> (foraminifera كبيرة)</td></tr>'
             '<tr><td>اليوم</td><td><b>الخليج العربي</b> = بقايا محيط Tethys المنقرض · قبل 120 مليون سنة لم يكن الأطلسي موجودًا، والمحيط كان <b class="en">Panthalassa</b></td></tr></table>'
             f'<div class="ex">{S} “The ancient sea open ~120 Ma whose closure formed Oman\'s geology is called ___” → <b>Tethys</b><br>'
             f'{S} Final 2020: “In consideration of the Tertiary rocks in Oman” → <b>Oman was covered by sea</b><br>'
             f'{S} “Similar to the Tertiary sediments, the ___ (two words) rocks also formed on the continental shelf as shallow-marine sediments” → <b>Hajar Supergroup</b></div></div>'
             f'<div>{im(14, "42mm")}<div class="cap">Tethys at 120 Ma and today (slide)</div>{im(40, "44mm")}<div class="cap">B emplacement: ophiolite + Hawasina pushed onto Oman (slide)</div></div></div>')
    # 3. unconformity
    B.append(f'<h2>{S} 3. عدم التوافق الرئيسي (Q10.B = 2 درجة)</h2><div class="t2"><div>{im(57, "62mm")}<div class="cap">Angular unconformity between the pre-Permian and the Hajar Supergroup (slide)</div></div><div>'
             '<div class="ans"><b>الجواب:</b> داخل <b>السلسلة A</b>، ونوعه <b class="en">Angular unconformity</b>.</div>'
             '<table class="k"><tr><td>تحت السطح</td><td>طبقات <b>مائلة</b>: Kharus Formation من <b>Pre-Permian (A<sub>PP</sub>)</b></td></tr>'
             '<tr><td>فوق السطح</td><td>طبقات <b>شبه أفقية</b>: Saiq Formation من <b>Hajar Supergroup (A<sub>C</sub>)</b></td></tr>'
             '<tr><td>الفجوة الزمنية</td><td>حوالي <b>300 مليون سنة</b></td></tr>'
             '<tr><td>كيف تكوّن</td><td>ترسيب ← رفع وميلان وتعرية ← هبوط ← ترسيب جديد فوقها (مراحل الرسم في الشريحة)</td></tr></table>'
             '<div class="ex">Final Q10.B: “There is a major unconformity within Supersequence ___ and the type of the unconformity is ___” → <b>A · angular</b></div>'
             '<div class="small">في العمود، طبقات <b class="en">conglomerate</b> تظهر عند حدود السلاسل.</div></div></div>')
    # 4. ophiolite
    B.append(f'<h2 class="pb">{S} 4. أفيوليت سمائل (Q10.C + Q10.D = 4 درجات)</h2><div class="t2"><div>'
             '<table class="k"><tr><td><b>ما هو؟</b></td><td>قطعة من <b>الغلاف الصخري المحيطي</b> لمحيط Tethys (قشرة + وشاح علوي) دُفعت فوق القارة. أفيوليت عُمان <b>الأكبر في العالم</b>، وكتله بسماكة تصل إلى <b>16 km</b>.</td></tr>'
             '<tr><td><b>من الأسفل للأعلى</b></td><td><b>Mantle peridotite</b> ← Moho (transition zone) ← <b>Layered gabbro</b> ← <b>Sheeted dykes</b> ← <b>Pillow lavas</b> (lava flows) ← رواسب عميقة / chert</td></tr>'
             '<tr><td><b>تحته</b></td><td><b>Metamorphic sole</b>، ثم Hawasina</td></tr></table>'
             f'<div class="ex">{S} Final 10.C: “Samail Ophiolite is composed of different rocks, from bottom to top: ___” → peridotite, layered gabbro, sheeted dykes, pillow lavas (+ sediments)<br>'
             f'{S} Final 2020 (T/F): “The ophiolites of Oman are major parts of the island arc in the ancient Tethys” → <b>F</b> (oceanic lithosphere)<br>'
             f'{S} (T/F): “Oman\'s geology is unique because of the complete sequence of ophiolites” → <b>T</b><br>'
             f'{S} Final 2020 (T/F): “The chromites in Oman are found in supersequence B and not C” → <b>T</b><br>'
             f'{S} Old final (3 pts): “What is meant by Samail Ophiolite?” → the definition above</div>'
             '<div class="note">🔑 من الأسفل: <b class="en">P-G-S-P-S</b> = Peridotite، Gabbro، Sheeted dykes، Pillows، Sediments.</div></div>'
             f'<div>{im(69, "70mm")}<div class="cap">Oceanic lithosphere vs the Oman ophiolite (slide)</div></div></div>')
    B.append(f'<h3>{S} Pillow lava ورسمها (Q10.D)</h3><div class="t2"><div>{im(71, "55mm")}<div class="cap">Wadi Jizi pillow lavas (slide)</div></div><div>'
             '<div class="ans">من الشريحة: <b>قاعدة</b> الوسادة تنساب في الفراغ بين الوسادتين اللتين تحتها فتأخذ <b>شكل V</b>، و<b>قمتها مستديرة محدّبة</b>. إذا رأيت الـ V في الأعلى فالطبقات <b>مقلوبة</b>.</div>'
             '<div class="small">ارسم 3 وسائد في الأسفل ووسادتين فوقهما: القمة مستديرة، والقاعدة مدبّبة داخل الفراغ، وسهم «UP».</div><div class="box"></div><div class="cap">تدرّب على الرسم هنا</div></div></div>')
    # 5. others
    B.append(f'<h2>5. معلومات أخرى</h2><div class="t2"><div><table class="k">'
             f'<tr><td>{S}</td><td><b class="en">Hawasina</b> = رواسب قاع بحر عميق قديمة دُفعت فوق الرصيف القاري<div class="ex">Final 2020 (Fill): “___ Formation is the main unit that comprises ancient deep-sea floor sediments obducted…” → <b>Hawasina</b></div></td></tr>'
             f'<tr><td>{S}</td><td><b>قلب الجبل الأخضر</b> يمثل السلسلة <b>A</b>: الطبقات القديمة مكشوفة في سيح حطاط وحول الجبل الأخضر<div class="ex">Final 2020: “The core of the Jabal Akhdar represents the supersequence ___” → <b>A</b></div></td></tr>'
             f'<tr><td>{O}</td><td>أقدم صخور عُمان: <b>granite و gneiss</b> أكثر من <b>800 Ma</b> = الدرع العربي (Arabian Shield)، وفوقها صخور بركانية ورسوبية أكثر من 500 Ma</td></tr>'
             f'<tr><td>{O}</td><td>في الصور الحقلية: <b>CT</b> فوق <b>BO</b> وفوق <b>BH</b> مباشرة (الترتيب في العمود)</td></tr></table></div>'
             f'<div>{im(51, "58mm")}<div class="cap">Geological map of northern Oman: basement of the Arabian continent (slide)</div></div></div>')
    B.append('<h2>⚠️ الفخاخ</h2><div class="chk"><div>• الأفيوليت <b>فوق</b> Hawasina، وليس تحتها. والـ Metamorphic Sole بينهما.</div>'
             '<div>• الأفيوليت <b>غلاف صخري محيطي</b>، وليس قوسًا بركانيًا (island arc).</div><div>• Hajar Supergroup في <b>A</b>، وليس في B.</div>'
             '<div>• عدم التوافق الرئيسي <b>داخل A</b> (بين A<sub>PP</sub> و A<sub>C</sub>)، ونوعه <b>angular</b>.</div><div>• رتّب الأفيوليت <b>من الأسفل</b> كما يطلب السؤال، لا من الأعلى.</div></div>')
    QS = [('Fill supersequence B (top → bottom)', 'Ophiolite · Metamorphic Sole · Hawasina'), ('Fill supersequence A (top → bottom)', 'Hajar Supergroup · Pre-Permian'),
          ('Supersequence C = ?', 'Tertiary (shallow-marine limestone)'), ('Major unconformity: within which supersequence? type?', 'A · angular'),
          ('Ophiolite from bottom to top', 'peridotite → layered gabbro → sheeted dykes → pillow lavas → sediments'), ('Ophiolite of Oman = island arc? (T/F)', 'F: Tethyan oceanic lithosphere'),
          ('Chromite is found in supersequence…', 'B (in the ophiolite)'), ('Deep-sea sediments obducted onto the platform = ___ Formation', 'Hawasina'),
          ('Core of Jabal Akhdar = supersequence…', 'A'), ('The ancient ocean whose closure formed Oman\'s geology', 'Tethys'),
          ('Tertiary rocks mean Oman was…', 'covered by sea'), ('How does pillow lava show way up?', 'rounded top, V-shaped base between the pillows below')]
    B.append('<h2>✍️ اختبر نفسك (غطِّ عمود الإجابة)</h2><table class="st"><tr><th>#</th><th>Question</th><th>Answer</th></tr>'
             + ''.join(f'<tr><td>{i}</td><td class="en">{a}</td><td>{b}</td></tr>' for i, (a, b) in enumerate(QS, 1)) + '</table>'
             '<div class="small">المصدر: محاضرة الدكتورة Geology of Oman (الشرائح 7، 9–11، 14، 38–43، 51، 57–58، 69، 71، 86) وأسئلة الاختبارات السابقة.</div>')
    bp.render('15_OMAN_SMART_STUDY', ''.join(B), 'Oman — smart study')

if __name__ == '__main__':
    build()
