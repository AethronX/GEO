# 14 — Smart study sheet for the two dating lectures (doctor's slides), each point tagged with how past exams asked it.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_pack as bp, mockfigs as F, mocks3
from build_draw import uri
IMG = bp.OUT / 'lecture_slides' / 'dating'
def im(k, w='100%', mh='60mm'): return f'<img src="{uri(IMG / (k + ".png"), 900)}" style="width:{w};max-height:{mh};object-fit:contain;display:block;margin:2px auto;border:1px solid #cfd8d6">'
S = '<b>★</b>'   # came in past exams
O = '○'          # lecture only
bp.CSS += '''.t2{display:grid;grid-template-columns:1fr 1fr;gap:8px;align-items:start}.cap{font-size:9.5px;text-align:center;color:#555}
table.k td{vertical-align:top;font-size:11px}.ex{font-size:10px;color:#333;direction:ltr;text-align:left;font-family:Inter}.hot{border:2px solid #111;border-radius:8px;padding:5px 9px;margin:6px 0}
.st td:last-child{font-family:Inter;direction:ltr;text-align:left}'''

def build():
    q7 = mocks3.EXAMS[0]['q7']
    B = [f'''<div class="cover" style="padding:8px 12px"><h1 style="font-size:22px">14 — مذاكرة ذكية: التأريخ النسبي والمطلق</h1>
<div class="sub">من محاضرتي الدكتورة فقط: <span class="en">Relative Dating</span> و <span class="en">Numerical (Absolute) Dating</span>. ⏱ حوالي 60 دقيقة.</div>
<div class="hot">{S} = جاء في الاختبارات السابقة (ركّز عليه) · {O} = موجود في المحاضرة ولم يأتِ في الأوراق التي حللتها (اقرأه مرة واحدة)<br>
<b>وزنهما في الفاينل المكتوب:</b> Q7 المقطع الجيولوجي (6 درجات) + Q9.C منحنى التحلل (4 درجات) + أسئلة T/F و MCQ.</div></div>''']

    # ---------- RELATIVE ----------
    B.append('<h2>الجزء 1: التأريخ النسبي <span class="en">Relative Dating</span></h2>'
             '<div class="note"><b class="en">Relative dating</b> = ترتيب الصخور والأحداث حسب تسلسل تكوّنها <b>بدون أرقام</b>. · <b class="en">Absolute (numerical) dating</b> = عدد السنين الفعلي، ويُحسب بالتأريخ الإشعاعي.</div>'
             '<table class="k"><tr><th>المبدأ</th><th>المعنى</th><th>كيف جاء في الاختبار</th></tr>'
             f'<tr><td>{S} 1. <b class="en">Superposition</b><div class="small en">Nicolaus Steno, 1669</div></td><td>في الطبقات غير المضطربة: <b>الأقدم في الأسفل</b> والأحدث في الأعلى</td><td class="ex">“In undisturbed layers the oldest is at the bottom: principle of ___” → superposition</td></tr>'
             f'<tr><td>{O} 2. <b class="en">Original horizontality</b></td><td>الرواسب تترسب <b>أفقيًا</b>، والطبقات المسطحة لم تتعرض للاضطراب</td><td>—</td></tr>'
             f'<tr><td>{S} 3. <b class="en">Cross-cutting</b></td><td>ما <b>يقطع</b> طبقة (dike، fault) <b>أحدث</b> منها</td><td class="ex">Final Q7: a dike is younger than every layer it cuts</td></tr>'
             f'<tr><td>{S} 4. <b class="en">Inclusions</b></td><td>القطعة المحتواة <b>أقدم</b>، والصخر الذي يحتويها <b>أحدث</b></td><td class="ex">Final 2020 (T/F): “Included fragments are always older than the rock in which they occur” → <b>T</b><br>Final: “related to relative dating?” → <b>both including fragments and superposition</b></td></tr>'
             f'<tr><td>{S} 5. <b class="en">Unconformity</b></td><td>فجوة في السجل الصخري بسبب <b>التعرية و/أو عدم الترسيب</b></td><td class="ex">Final Q7.d and Oman Q10.B: “what type of unconformity?”</td></tr></table>'
             f'<div class="t2"><div>{im("R5", mh="52mm")}<div class="cap">Cross-cutting: dikes and faults cut older layers (slide)</div></div><div>{im("R6", mh="52mm")}<div class="cap">Inclusions: (a) granite fragments in sandstone → granite older · (b) sandstone fragments in granite → granite younger (slide)</div></div></div>')
    B.append('<h3>أنواع عدم التوافق (الأهم في هذا الجزء)</h3><table class="k"><tr><th>النوع</th><th>تحت السطح</th><th>فوق السطح</th><th>كيف جاء في الاختبار</th></tr>'
             f'<tr><td>{S} <b class="en">Angular</b></td><td>طبقات <b>مائلة</b></td><td>طبقات أفقية</td><td class="ex">“involves tilting of strata” → angular unconformity</td></tr>'
             f'<tr><td>{S} <b class="en">Disconformity</b></td><td>طبقات رسوبية <b>موازية</b></td><td>طبقات رسوبية موازية</td><td class="ex">Final 2020: “rocks beneath a disconformity can be” → <b>flat-lying cherts + flat-lying sandstones</b></td></tr>'
             f'<tr><td>{S} <b class="en">Nonconformity</b></td><td>صخر <b>ناري أو متحول</b></td><td>طبقات رسوبية</td><td class="ex">cross-section with granite under the erosion surface</td></tr></table>'
             f'<div class="t2"><div>{im("R11", mh="46mm")}<div class="cap">The three types side by side (slide)</div></div><div>{im("R12", mh="46mm")}<div class="cap">Grand Canyon: several unconformities in one section (slide)</div></div></div>')
    B.append(f'<h3>طريقة حل سؤال المقطع (Q7) خطوة بخطوة</h3><div class="t2"><div>{F.xsec(q7["spec"])}</div><div>'
             '<ol><li>رتّب من <b>الأسفل للأعلى</b> (superposition).</li><li>كل <b>dike أو fault</b> أحدث من كل ما يقطعه (cross-cutting).</li><li><b>الخط المتموج</b> = عدم توافق، وكل ما فوقه أحدث من كل ما قطعه.</li>'
             '<li>طبقة <b>تحت</b> لافا مؤرخة ← <b>أقدم منها</b>. طبقة <b>فوقها</b> ← <b>أحدث منها</b>. dike مؤرخ يقطع طبقة ← الطبقة <b>أقدم منه</b>.</li><li>اكتب العمر هكذا: <b>older than __ and younger than __</b>.</li></ol>'
             f'<div class="ans en"><b>Example (the sketch):</b> {q7["a"][0]} → {q7["a"][1]}<br>{q7["b"][0]} → {q7["b"][1]}<br>{q7["d"][0]} → {q7["d"][1]}</div>'
             '<div class="small">رسم تدريبي من إعدادي على نمط سؤال الفاينل، وليس من الأوراق الأصلية.</div></div></div>')
    B.append('<h3>الأحافير <span class="en">Fossils</span></h3><div class="t2"><div><table class="k">'
             f'<tr><td>{O}</td><td><b class="en">Fossil</b> = بقايا أو آثار حياة ما قبل التاريخ</td></tr>'
             f'<tr><td>{O}</td><td>الأنواع: بقايا حديثة (أسنان، عظام) · حيوان كامل · <b class="en">petrified</b> (تحوّل إلى حجر) · <b class="en">mold</b> (الطبعة) و <b class="en">cast</b> (الطبعة بعد امتلائها بالمعادن) · <b class="en">carbonization</b> (غشاء كربوني) · <b class="en">tracks</b> (آثار أقدام) · <b class="en">burrows</b> (جحور) · <b class="en">coprolites</b> (روث متحجر) · <b class="en">gastroliths</b> (حصى المعدة المصقولة)</td></tr>'
             f'<tr><td>{O}</td><td>شروط الحفظ: <b>الدفن السريع</b> + <b>وجود أجزاء صلبة</b></td></tr>'
             f'<tr><td>{S}</td><td><b class="en">Index fossils</b>: <b>منتشرة جغرافيًا</b> + عاشت <b>فترة زمنية قصيرة</b> (وتطوّرت بسرعة). <div class="ex">MCQ: widespread, abundant, short time span → <b>index fossils</b></div></td></tr>'
             f'<tr><td>{S}</td><td><b class="en">Correlation</b> = مطابقة صخور بنفس العمر في مناطق مختلفة، وتعتمد على الأحافير. <b class="en">Faunal succession</b>: الكائنات تتعاقب بترتيب محدد (William Smith). <div class="ex">MCQ: fossils give the age and characteristics of sedimentary rocks</div></td></tr>'
             f'</table></div><div>{im("R14", mh="62mm")}<div class="cap">Types of fossils (slide)</div></div></div>')

    # ---------- ABSOLUTE ----------
    B.append('<h2 class="pb">الجزء 2: التأريخ المطلق <span class="en">Numerical (Absolute) Dating</span></h2>'
             f'<div class="t2"><div><table class="k"><tr><td>{O}</td><td>النواة: <b class="en">protons</b> (+، لها كتلة) و <b class="en">neutrons</b> (متعادلة، لها كتلة). والـ <b class="en">electrons</b> (−) تدور حولها.</td></tr>'
             f'<tr><td>{O}</td><td><b class="en">Atomic number</b> = عدد البروتونات · <b class="en">Mass number</b> = بروتونات + نيوترونات</td></tr>'
             f'<tr><td>{O}</td><td><b class="en">Isotope</b> = نفس العنصر بعدد نيوترونات مختلف ← mass number مختلف (C-12، C-13، C-14)</td></tr>'
             f'<tr><td>{O}</td><td><b class="en">Radioactivity</b> = تغيّر (تحلل) تلقائي في أنوية الذرات</td></tr></table>'
             '<table class="k"><tr><th>نوع التحلل</th><th>ماذا يحدث</th><th>Mass</th><th>Atomic no.</th></tr>'
             f'<tr><td>{O} <b class="en">Alpha</b></td><td>خروج 2 بروتون + 2 نيوترون</td><td class="en">−4</td><td class="en">−2</td></tr>'
             f'<tr><td>{S} <b class="en">Beta</b></td><td>نيوترون يتحول إلى بروتون، ويخرج إلكترون</td><td class="en">no change</td><td class="en"><b>+1</b></td></tr>'
             f'<tr><td>{O} <b class="en">Electron capture</b></td><td>النواة تلتقط إلكترونًا، فيتحد مع بروتون ليصبح نيوترون</td><td class="en">no change</td><td class="en">−1</td></tr></table>'
             '<div class="ex">MCQ: beta emission → “the atomic number increases by 1” (mass unchanged)</div></div>'
             f'<div>{im("A7", mh="80mm")}<div class="cap">Types of radioactive decay (slide)</div></div></div>')
    B.append(f'<h3>{S} عمر النصف (أهم جزء: Q9.C + أسئلة حسابية)</h3><div class="t2"><div><table class="k">'
             '<tr><td><b class="en">Parent</b></td><td>النظير المشع غير المستقر</td></tr><tr><td><b class="en">Daughter product</b></td><td>النظير الناتج من تحلل الـ parent</td></tr>'
             '<tr><td><b class="en">Half-life</b></td><td>الزمن اللازم لتحلل <b>نصف</b> الأنوية المشعة في العينة</td></tr></table>'
             '<div class="note">المبدأ: <b>النسبة</b> التي تتحلل في كل عمر نصف ثابتة دائمًا (<b>50%</b>)، لكن <b>عدد</b> الذرات المتحللة يقل باستمرار. ونسبة الـ parent إلى الـ daughter تعطي العمر.</div>'
             '<table class="k"><tr><th>أعمار النصف n</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th></tr><tr><td>Parent باقٍ</td><td>100%</td><td><b>50%</b></td><td><b>25%</b></td><td><b>12.5%</b></td><td><b>6.25%</b></td></tr>'
             '<tr><td>Parent : Daughter</td><td>—</td><td>1:1</td><td>1:3</td><td><b>1:7</b></td><td>1:15</td></tr></table>'
             '<div class="fx" style="direction:ltr;text-align:left;font-family:Inter;border:1px dashed #555;border-radius:6px;padding:4px 8px">age = n × half-life</div>'
             '<div class="ex"><b>Final:</b> HL 50,000 yr, sample 200,000 yr → n = 4 → <b>1/16</b> left<br><b>Final:</b> HL 10,000 yr, 12.5% left → n = 3 → <b>30,000 yr</b><br>'
             'Bank: 1000 atoms, HL 50 yr, after 200 yr → n = 4 → <b>62.5</b> atoms</div></div>'
             f'<div>{im("A10", mh="70mm")}<div class="cap">The radioactive decay curve (slide): parent falls, daughter rises; read the half-life at 50%</div></div></div>')
    B.append(f'<h3>النظائر المستخدمة <span class="en">(Table 18.1 in the slides)</span></h3><div class="t2"><div><table class="k"><tr><th>Parent</th><th>Daughter</th><th>Half-life</th></tr>'
             + ''.join(f'<tr><td class="en">{a}</td><td class="en">{b}</td><td class="en">{c}</td></tr>' for a, b, c in [('Uranium-238', 'Lead-206', '4.5 billion yr'), ('Uranium-235', 'Lead-207', '713 million yr'), ('Thorium-232', 'Lead-208', '14.1 billion yr'), ('Rubidium-87', 'Strontium-87', '47.0 billion yr'), ('Potassium-40', 'Argon-40', '1.3 billion yr')])
             + f'</table><div class="small">{O} من المحاضرة. القائمة في الشرائح تضيف أيضًا Carbon-14 و Tritium (³H).</div></div><div><table class="k">'
             f'<tr><td>{S}</td><td><b class="en">Carbon-14</b>: عمر النصف <b>5730 سنة</b> فقط ← لتأريخ الأحداث <b>الحديثة جدًا</b>، ويتكوّن في <b>الغلاف الجوي العلوي</b>.<div class="ex">Bank: C-14, 12.5% left → 3 × 5730 = 17,190 yr</div></td></tr>'
             f'<tr><td>{O}</td><td>مصادر الخطأ: يجب أن يكون النظام <b>مغلقًا</b> (closed system)، ونستخدم عينات <b>حديثة غير متجوّية</b> فقط.</td></tr>'
             f'<tr><td>{O}</td><td>الأهمية: صخور عمرها <b>أكثر من 3 مليار سنة</b> ← الزمن الجيولوجي هائل.</td></tr>'
             f'<tr><td>{S}</td><td>التأريخ المطلق يعتمد على <b>التحلل الإشعاعي</b>، وليس على osmosis.<div class="ex">T/F: “absolute dating is based on osmosis” → F</div></td></tr></table></div></div>')

    # ---------- TRAPS + SELF TEST ----------
    B.append('<h2>⚠️ الفخاخ</h2><div class="chk">'
             '<div>• النسبة <b>1:7</b> تعني أن 1/8 باقٍ = <b>3</b> أعمار نصف، وليس 7.</div><div>• احسب <b>n</b> أولًا، ثم اضرب في عمر النصف.</div>'
             '<div>• في الـ inclusions: القطعة <b>أقدم</b>، والصخر المحيط بها <b>أحدث</b>.</div><div>• الطبقة <b>فوق</b> سطح عدم التوافق أحدث من كل ما قطعه السطح.</div>'
             '<div>• Disconformity = طبقات <b>موازية</b> (لا ميلان، ولا صخر ناري).</div><div>• Beta: الـ atomic number <b>يزيد</b> 1، والـ mass <b>لا يتغير</b>.</div></div>')
    QS = [('What is the principle: oldest layer at the bottom?', 'Superposition'), ('A dike cuts layers A–C. Is it older or younger than C?', 'Younger (cross-cutting)'),
          ('Granite pebbles inside a sandstone: which is older?', 'The granite (inclusions)'), ('Tilted layers under flat layers = ?', 'Angular unconformity'),
          ('Igneous rock under sedimentary layers = ?', 'Nonconformity'), ('Parallel layers with an erosion surface = ?', 'Disconformity'),
          ('Two properties of an index fossil?', 'Widespread + short time span'), ('Beta emission: atomic number? mass number?', '+1 · unchanged'),
          ('Alpha emission: atomic number? mass number?', '−2 · −4'), ('Parent : daughter = 1 : 3 → how many half-lives?', '2'),
          ('HL 2 m.y., 12.5% parent left → age?', '6 m.y.'), ('Why is C-14 used only for recent events?', 'Short half-life (5730 yr)')]
    B.append('<h2>✍️ اختبر نفسك (غطِّ عمود الإجابة)</h2><table class="st"><tr><th>#</th><th>Question</th><th>Answer</th></tr>'
             + ''.join(f'<tr><td>{i}</td><td class="en">{a}</td><td>{b}</td></tr>' for i, (a, b) in enumerate(QS, 1)) + '</table>'
             '<div class="small">المصدر: محاضرتا الدكتورة (Relative Dating و Numerical (Absolute) Dating) وأسئلة الاختبارات السابقة. الرسم التدريبي للمقطع من إعدادي. سلّم الزمن الجيولوجي (Precambrian → Cenozoic) في محاضرة منفصلة وليس في هذين الملفين.</div>')
    bp.render('14_DATING_SMART_STUDY', ''.join(B), 'Dating — smart study')

if __name__ == '__main__':
    build()
