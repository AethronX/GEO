# 16 — New review of the Spring 2025 papers (Drive folder ERSC2101 → Exam): every question with its answer,
# the trap, the question pattern, topic-share comparison with the older finals, and Dr. Amani's question style.
import sys, pathlib, html
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_pack as bp
e = html.escape
bp.CSS += '''table.q td{vertical-align:top;font-size:10.6px;padding:3px 5px}table.q td.en{direction:ltr;text-align:left;font-family:Inter}
.op{font-size:9.6px;color:#333}.ck{font-size:15px;text-align:center;width:16px}.pt{font-size:9px;border:1px solid #333;border-radius:7px;padding:0 5px;white-space:nowrap}
.box2{border:2px solid #111;border-radius:8px;padding:6px 10px;margin:6px 0}table.sh td{text-align:center;font-size:11px}table.sh td:first-child{text-align:right}
.up{font-weight:800}.grid2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.pat{border:1.3px solid #333;border-radius:8px;padding:5px 8px;font-size:10.6px}
.pat b.h{font-size:11.5px}.pat .en{direction:ltr;text-align:left;font-family:Inter;font-size:10px;color:#222}'''

# pattern keys → (Arabic name, what she does, how to beat it)
PAT = {
 'DEF':  ('المبدأ ↔ تعريفه', 'تعطيك تعريف المبدأ وتطلب اسمه، أو العكس', 'احفظ جملة واحدة لكل مبدأ: present is the key to the past = Uniformitarianism'),
 'ANA':  ('سؤال التشبيه', '«A is to B, as C is to D»', 'حوّلها لعلاقة: intrusive ↔ extrusive بنفس التركيب'),
 'NOT':  ('النفي: NOT / EXCEPT / except', 'ثلاثة خيارات صحيحة وواحد غريب', 'ضع ✓ أو ✗ بجانب كل خيار، والإجابة هي ✗ الوحيدة'),
 'FLIP': ('T/F بكلمة مقلوبة', 'جملة من الكتاب مع تغيير كلمة أو كلمتين', 'ابحث عن الكلمة المقلوبة: less/more، destroyed/created، only، millions/billions'),
 'GRAPH':('سؤال على رسم أو جدول', '«Based on the chart above… without precise calculations»، وأعمار نصف كسرية مثل 3.5', 'احسب n ثم قدّر بين قيمتين: 3.5 HL بين 12.5% و 6.25%'),
 'PROC': ('عملية ← ماذا يتغير؟', 'ماذا يحدث للعدد الذري والكتلي، أو ما ترتيب الأحداث', 'اكتب العملية كمعادلة صغيرة: p + e⁻ → n'),
 'ALL':  ('All of the above / more than one', '«All of the answers are correct» أو «more than one answer is applicable»', 'إذا كان كل خيار صحيحًا وحده، فاختر All. جاءت صحيحة في 3 أسئلة من 2025'),
 'LINK': ('ربط موضوعين', 'عُمان + Tethys، البركان + التعرية، المغناطيسية + حركة الصفائح', 'اسأل نفسك: ما السبب، وما النتيجة في الموضوع الآخر؟'),
 'WHY':  ('لماذا / ما السبب', 'من ملاحظاتها: لماذا الكواكب الخارجية أكبر، ولماذا تطبّقت الأرض', 'احفظ السبب مع المعلومة، لا المعلومة وحدها'),
}
# Spring 2025 final (MCQ) — number, topic, question, options, answer, why (Arabic), trap (Arabic), pattern
F = [
 (2, 9, 'Clastic (detrital) sedimentary rocks are classified primarily by:', 'A. mineral composition · B. angularity · C. sorting · D. grain size', 'D. Grain size', 'الرسوبية الفتاتية تُسمّى حسب حجم الحبيبات: conglomerate و sandstone و shale', 'التركيب المعدني يُستخدم للكيميائية، وليس للفتاتية', 'DEF'),
 (3, 5, 'Deep-earthquake focuses occur at:', 'A. divergent · B. convergent · C. transform · D. continental rifting', 'B. Convergent', 'الزلازل العميقة (أكثر من 300 km) فقط في مناطق الاندساس', 'Divergent و transform فيهما زلازل ضحلة فقط', 'DEF'),
 (4, 13, 'What happens to the atomic number and mass number during electron capture?', 'A. Z+1, A same · B. Z−1, A same · C. Z same, A+1 · D. Z−1, A+1', 'B. Z decreases by 1, A unchanged', 'بروتون + إلكترون ← نيوترون، فينقص البروتون والكتلة ثابتة', 'Beta emission عكسها: Z+1. و Alpha: Z−2 و A−4', 'PROC'),
 (5, 3, 'Basalt rock is a component of oceanic crust. (T/F)', '', 'T', 'القشرة المحيطية = basalt و gabbro', '', 'FLIP'),
 (6, 7, 'Gabbro is to basalt, as granite is to rhyolite. (T/F)', '', 'T', 'intrusive ↔ extrusive بنفس التركيب: gabbro ↔ basalt (mafic)، granite ↔ rhyolite (felsic)', 'لا تخلط: diorite ↔ andesite (intermediate)', 'ANA'),
 (7, 8, 'Felsic eruptions are comparatively less explosive and fast flowing. (T/F)', '', 'F', 'الفلسي: silica عالية ← لزوجة عالية ← انفجاري وبطيء', 'كلمتان مقلوبتان: less explosive و fast flowing (هذا وصف البازلتي)', 'FLIP'),
 (8, 12, 'Which is used by geologists to determine the relative ages in a rock sequence?', 'A. stratigraphy · B. fossils · C. cross-cutting relationship · D. all of these', 'D. All of these', 'الثلاثة أدوات للتأريخ النسبي', '', 'ALL'),
 (9, 2, 'Mid-ocean ridges are places where old oceanic crust is destroyed. (T/F)', '', 'F', 'Ridges تُنشئ قشرة جديدة، والقديمة تُستهلك في trenches (subduction)', 'destroyed ↔ created', 'FLIP'),
 (14, 13, 'Half-life 500 yr; only 6.25% of the parent is left. Estimate the age (no precise calculation):', 'A. 500 · B. 1000 · C. 1500 · D. 2000 yr', 'D. 2000 years', '100←50←25←12.5←6.25، أي 4 أعمار نصف × 500 = 2000', 'لا تضرب في 6.25 ولا تقسم. عُدّ القفزات', 'GRAPH'),
 (15, 13, 'Approximately how much of the parent isotope remains after 3.5 half-lives?', 'A. 16% · B. 12% · C. 4% · D. 8%', 'D. 8% (حسابيًا) ⚠️ NEEDS VERIFICATION', 'حسابيًا (½)^3.5 = 8.8%، بين 12.5% و 6.25%، والأقرب 8%. لكن الإجابة المظللة في ملف 2025 = <b>B. 12%</b>، ولا أعرف إن كان التظليل مفتاحًا رسميًا أو إجابة طالب', 'إذا أعطوك رسمًا فاقرأ القيمة من المنحنى عند 3.5. وإذا لم يوجد رسم فالعلم يقول ≈ 9%', 'GRAPH'),
 (16, 12, 'The principle of ___ states that the present is the key to the past.', 'A. original horizontality · B. superposition · C. faunal succession · D. uniformitarianism', 'D. Uniformitarianism', 'James Hutton: العمليات اليوم = العمليات في الماضي', '', 'DEF'),
 (17, 13, 'If the parent and daughter isotopes are both 50% of the total, how many half-lives have passed?', 'A. 0 · B. 1 · C. 2 · D. 3', 'B. 1', 'P:D = 1:1 = عمر نصف واحد = نقطة التقاطع في الرسم', '', 'GRAPH'),
 (18, 12, 'The principle of superposition states that ___.', 'A. younger strata overlie older strata · B. an intrusion is younger than the rock around it · C. the present is the key to the past · D. sediments are deposited horizontally', 'A. Younger strata overlie older strata', 'كل خيار = مبدأ مختلف: B = cross-cutting، C = uniformitarianism، D = original horizontality', 'اقرأ كل الخيارات: كلها مبادئ صحيحة، لكن واحدًا فقط اسمه superposition', 'DEF'),
 (19, 12, 'If an igneous dike cuts across a sequence of sedimentary beds, ___.', 'A. the dike is older · B. the beds are older · C. same time · D. cannot be determined', 'B. The beds must be older', 'Cross-cutting: ما يقطع أحدث مما يُقطع', '', 'PROC'),
 (21, 8, 'The volcanic neck is created:', 'A. during volcanic activity · B. after activity and sedimentation · C. after activity and the action of erosion · D. all correct', 'C. After volcanic activity + erosion', 'الصهارة تتصلب في القناة، ثم تعرّي التعرية المخروط اللين فيبقى العنق الصلب', 'ليس «All»: هنا خيار واحد فقط صحيح', 'LINK'),
 (22, 5, 'Body waves are seismic waves that ___.', 'A. cause most damage · B. are the last to arrive · C. spread out from the focus in all directions', 'C. Spread from the focus in all directions', 'P و S تنتشر داخل الأرض من البؤرة', 'A و B وصف موجات السطح (surface waves)', 'NOT'),
 (23, 2, 'Plate tectonics is a unifying idea that helps explain where and why there are ___ on Earth.', 'earthquakes · volcanoes · mountain belts · ridges & trenches · all', 'E. All of the answers are correct', 'جملة Tarbuck: النظرية تفسّر كل هذه المظاهر', '', 'ALL'),
 (24, 5, 'The Richter scale measures:', 'A. the smallest amplitude · B. the largest fault displacement · C. the energy released · D. the largest amplitude of seismic wave', 'D. The largest amplitude', 'ريختر = أكبر amplitude على الـ seismogram (مع تصحيح المسافة)', 'الطاقة = <b>Moment magnitude</b> (ملاحظة مكتوبة على ملف 2025)، أما ريختر فيقيس الـ amplitude', 'DEF'),
 (25, 10, 'Chlorite and zeolite are associated with low-grade metamorphism, whereas staurolite is an index mineral for intermediate grades. (T/F)', '', 'T', 'Index minerals: chlorite (منخفض) ← garnet / staurolite (متوسط) ← sillimanite (عالٍ). ✓ الإجابة المظللة في ملف 2025 = True، ومطابقة للكتاب', 'لو قلبوها: staurolite = low grade، فهي F', 'FLIP'),
 (26, 2, 'Which of the following indicates the direction of plate motion?', 'A. trend of magnetic reversal patterns · B. depth of subducting slab · C. trend of oceanic trenches', 'A. Magnetic reversal patterns', 'الشرائط المغناطيسية متماثلة على جانبي الـ ridge، فتدل على اتجاه الابتعاد عنه', '', 'LINK'),
 (27, 7, 'Which pair of extrusive and intrusive rocks have the same chemical composition?', 'A. andesite–granite · B. basalt–diorite · C. basalt–gabbro · D. granite–gabbro', 'C. Basalt & gabbro', 'كلاهما mafic', 'نفس فكرة سؤال 6 بصيغة ثانية', 'ANA'),
 (28, 8, 'Which of the following is NOT decreasing the magma viscosity?', 'A. water · B. gas · C. silica · D. temperature', 'C. Silica', 'silica تزيد اللزوجة. أما الماء والغاز والحرارة فتُنقصها', 'NOT: ابحث عن الوحيد الذي يعمل عكس الباقي', 'NOT'),
 (29, 10, 'Which of the following best describes metasomatism?', 'A. melting · B. mechanical breakdown · C. chemical alteration by hydrothermal fluids · D. recrystallization without chemical change', 'C. Chemical alteration by hydrothermal fluids', 'Metasomatism = تغيّر كيميائي بالسوائل الحارة', 'D = تعريف التحول العادي، وهو ليس metasomatism', 'DEF'),
 (30, 4, 'Factors that affect how rocks deform are (more than one answer):', 'A. temperature · B. confining pressure · C. rock type · D. time', 'A + B + C + D (all four)', 'الأربعة كلها عوامل تشوّه (ductile أو brittle)', 'لا تكتفِ باثنين: السؤال يقول more than one', 'ALL'),
 (31, 14, 'Hajar super-group is composed mainly of ___ and formed ___.', 'A. carbonate, during the opening of Tethys · B. carbonates, in the deep ocean · C. carbonate, before the opening of Tethys · D. …during supersequence B · E. …after obduction', 'A. Carbonate, during the opening of Tethys', 'من محاضرة عُمان: A<sub>C</sub> تكوّنت مع انفتاح Tethys (كربونات ضحلة على الرصيف)', 'C = Pre-Permian (قبل الانفتاح)، و E = Tertiary (بعد الإزاحة)', 'LINK'),
 (32, 4, 'All of the followings are related to folds except:', 'A. angle of plunge · B. axial plane · C. limb · D. displacement · E. antiform', 'D. Displacement', 'Displacement = إزاحة الصدع (faults)', '', 'NOT'),
]
QZ = [  # Spring 2025 Quiz 1 (Moodle)
 (1, 'The geosphere, hydrosphere and atmosphere are the only spheres interacting, and that interaction resulted in the biosphere. (T/F)', 'F', 'الأغلفة أربعة، والـ biosphere نفسه يتفاعل معها', 'FLIP'),
 (1, 'The solar system evolved from a rotating cloud called the solar nebula. (T/F)', 'T', 'Nebular hypothesis', ''),
 (1, 'Time scales for Earth\'s processes range from milliseconds to only a few millions of years. (T/F)', 'F', 'من milliseconds إلى billions of years', 'FLIP'),
 (3, 'The continental crust is thicker and less dense than the oceanic crust. (T/F)', 'T', 'قارية ≈ 35–70 km (granite)، ومحيطية ≈ 7 km (basalt، أكثف)', 'FLIP'),
 (1, 'The catastrophism theory describes the origin of the solar system from a rotating cloud of dust and gas. (T/F)', 'F', 'هذه الـ nebular hypothesis. Catastrophism = تغيّرات مفاجئة وعمر قصير للأرض', 'FLIP'),
 (1, 'The process by which a homogeneous Earth developed a dense core and a light crust is called:', 'Differentiation', 'الثقيل (Fe, Ni) غاص، والخفيف صعد', 'DEF'),
 (1, 'Outer planets are:', 'made of lighter gaseous materials', 'وأكبر حجمًا لأنها جمعت غاز H و He في المنطقة الباردة', 'WHY'),
 (1, 'The ___ refers to the sum total of all life on Earth.', 'Biosphere', '', 'DEF'),
 (1, 'Earth is one of the gas giant planets. (T/F)', 'F', 'الأرض terrestrial (صخرية)', 'FLIP'),
 (1, 'Oxygen existed before the formation of the Earth. (T/F)', 'T', 'إجابة Moodle المصحّحة: T (العناصر كانت في السديم)', ''),
 (2, 'Alternating magnetic anomalies form a stripe-like pattern parallel to:', 'Mid-oceanic ridges', 'دليل seafloor spreading', 'LINK'),
]
OLD = {t: bp.pct(bp.fin_t[t], bp.FIN_TOT) for t in bp.TOPICS}

def build():
    N = len(F); cnt = {t: sum(1 for q in F if q[1] == t) for t in bp.TOPICS}
    new = {t: round(100 * cnt[t] / N, 1) for t in bp.TOPICS}
    B = [f'''<div class="cover" style="padding:8px 12px"><h1 style="font-size:22px">16 — مراجعة جديدة: أسئلة 2025 + أسلوب الدكتورة أماني</h1>
<div class="sub">المصدر: مجلد Drive «ERSC2101 ← Exam»: فاينل MCQ (غالبًا <b>Spring 2025</b>) + Quiz 1 Spring 2025 + ملاحظات الدكتورة. ⏱ حوالي 40 دقيقة.</div>
<div class="box2">✅ <b>كل سؤال مع إجابته</b> (لا أسئلة بدون إجابة) · ☐ ضع ✓ إذا عرفته قبل النظر · <b>النمط</b> = أسلوب الصياغة (شرحه في الصفحة 2)<br>
⚠️ هذا <b>تحليل</b> لاختبار واحد ({N} سؤالًا ظاهرًا)، وليس توقعًا لأسئلة الغد. الأسئلة 1 و 10–13 و 20 <b>غير موجودة في الملف</b> (غالبًا كانت على رسم).</div></div>''']
    B.append('<h2>0. ماذا تعلّمت من كل ملف يخص الدكتورة؟</h2><table class="q"><tr><th>الملف</th><th>أهم ما فيه لك</th></tr>'
             + ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td></tr>' for a, b in [
               ('Course Outline (Dr. Amani = منسقة المقرر)', 'الفاينل <b>45%</b> · <b>نفس الـ 13 موضوعًا</b> في ملفاتك ✅ (لا يوجد Topic 11، فهو رحلة ميدانية) · الكتاب: <b>Tarbuck & Lutgens, Essentials of Geology</b> · الفاينل يقيس CLO1 و CLO2 و CLO3 فقط'),
               ('ماذا يقيس الفاينل (CLO)', '<b>CLO1</b>: نظريات أصل الأرض + أنواع الصخور و<b>بيئتها التكتونية</b> + الصدوع والطيات مع الإجهاد (<b>tensional / compressional / shear</b>) · <b>CLO2</b>: مقاطع عرضية ورسم صدوع وطيات · <b>CLO3</b>: «كم ابن وكم أب ← كم سنة» · أما <b>CLO4</b> (التعرّف على الصخور) فهو <b>للمختبر فقط</b>'),
               ('فاينل 2025 (MCQ)', 'كل الإجابات المظللة تطابق إجاباتي، <b>ما عدا سؤال 15</b> (انظر الجدول) · الأسئلة 1 و 10–13 و 20 غير موجودة حتى في الملف الأصلي'),
               ('محاضراتها: التأريخ وعُمان (2024)', 'شرائح من Tarbuck مع صورها · عُمان: A / B / C + Tethys (تحقّقت منها في الملف 15)'),
               ('ملاحظات الفصل الأول', 'أسئلة «لماذا»: مصدر الحرارة، لماذا الكواكب الخارجية أكبر، differentiation، S لا تمر في السائل'),
               ('Lab 10: Dating', '<b>4 مبادئ</b>: horizontality، superposition، cross-cutting، و<b>inclusions</b> (الشظايا أقدم من الطبقة التي تحويها) · 3 أنواع unconformity · المعادلة t = (1/λ) ln(1 + D/P)، λ = 0.693 / HL (للمختبر غالبًا)'),
               ('ملفات ملاحظاتها الكبيرة (4 ملفات)', '❌ صور ممسوحة 80–340 MB، لم أستطع قراءتها'),
             ]) + '</table>')
    # 1. shares
    rows = ''
    for t in sorted(bp.TOPICS, key=lambda t: -new[t]):
        d = new[t] - OLD[t]; ar = '⬆⬆' if d >= 7 else '⬆' if d >= 3 else '⬇⬇' if d <= -7 else '⬇' if d <= -3 else '='
        rows += f'<tr><td>T{t} {bp.TAR[t]}</td><td>{OLD[t]}%</td><td><b>{new[t]}%</b> ({cnt[t]})</td><td class="up">{ar}</td></tr>'
    B.append('<h2>1. هل تغيّرت نسب التركيز؟</h2><div class="grid2"><div><table class="sh"><tr><th>الموضوع</th><th>الفاينلات القديمة</th><th>فاينل 2025</th><th>التغيّر</th></tr>' + rows + '</table></div><div>'
             '<div class="box2"><b>الخلاصة:</b><br>① <b>التأريخ (النسبي + المطلق) = 31%</b> من الأسئلة الظاهرة، وهو <b>أكبر جزء</b>. ومعه غالبًا أسئلة الرسم المفقودة (10–13). ⬆<br>'
             '② <b>البراكين والزلازل ارتفعت</b>: 3 أسئلة لكل منهما. ⬆<br>③ <b>الصفائح</b> ما زالت مهمة، لكن أقل من قبل. ⬇<br>'
             '④ <b>عُمان</b> سؤال MCQ واحد فقط (Hajar + Tethys)، وليس 10 درجات كتابية كما في الفاينل المكتوب القديم. ⬇<br>'
             '⑤ <b>المعادن وأصل الأرض:</b> صفر في الفاينل الظاهر، لكنهما في Quiz 1. لا تتركهما، وراجعهما بسرعة.</div>'
             '<div class="note"><b>تغيّر الشكل أيضًا:</b> فاينل 2025 <b>MCQ + T/F</b> مع رسم بياني، وليس أسئلة كتابية ورسم كما في الفاينل المكتوب القديم. استعد للاثنين، لكن تدرّب على <b>سرعة الـ MCQ</b>.</div>'
             '<div class="small">سؤال واحد = حوالي 4%، فالفروق الصغيرة (=) ليست تغيّرًا حقيقيًا.</div></div></div>')
    # 2. decoding
    cards = ''.join(f'<div class="pat"><b class="h">{k} · {a}</b><br>🔎 {b}<br>✅ <b>{c}</b><div class="en">e.g. ' + (' · '.join(f'Q{q[0]}' for q in F if q[7] == k)[:60] or 'Quiz 1: outer planets + her Chapter-1 notes') + '</div></div>' for k, (a, b, c) in PAT.items())
    B.append('<h2>2. فك شفرة الدكتورة أماني: كيف تصيغ الأسئلة؟</h2><div class="grid2">' + cards + '</div>'
             '<div class="box2"><b>🔑 القواعد الذهبية لأسلوبها:</b><br>'
             '• <b>أغلب جُملها من كتاب Tarbuck حرفيًا</b>، وفي T/F تغيّر كلمة واحدة. اقرأ الجملة كلمة كلمة، وانتبه لـ <b>only، all، never، less، more، destroyed</b>.<br>'
             '• <b>خيارات MCQ = مبادئ أو مفاهيم صحيحة كلها، لكن واحد فقط يطابق</b> (مثل سؤال 18). لا تختر أول خيار صحيح علميًا، بل اختر <b>المطابق للمصطلح المسؤول عنه</b>.<br>'
             '• <b>«All of the above» جاءت صحيحة 3 مرات من 3</b> عندما كان كل خيار صحيحًا وحده. لكن في سؤال 21 كانت «All» موجودة <b>وخاطئة</b>، فتحقّق من كل خيار.<br>'
             '• <b>تكرر الفكرة بصيغتين</b>: سؤال 6 (تشبيه) = سؤال 27 (MCQ). إذا عرفت الفكرة فزت بسؤالين.<br>'
             '• <b>أعمار النصف: تقدير لا حساب</b> («without precise calculations»)، مع أعمار نصف <b>كسرية</b> (3.5).<br>'
             '• <b>ملاحظاتها في الفصل الأول كلها «لماذا»</b>: لماذا الكواكب الخارجية أكبر؟ لماذا لم تتكوّن الأرض طبقة واحدة؟ ما مصدر الحرارة؟</div>')
    # 3. final questions
    def row(q):
        n, t, qq, op, a, why, trap, p = q
        return (f'<tr><td class="ck">☐</td><td>{n}</td><td class="en">{e(qq)}' + (f'<div class="op">{e(op)}</div>' if op else '') + f'</td>'
                f'<td><b class="en" style="font-family:Inter">{a}</b><div class="small">{why}</div>' + (f'<div class="small">⚠️ {trap}</div>' if trap else '') + f'</td><td><span class="pt">{p}</span><br><span class="small">T{t}</span></td></tr>')
    B.append('<h2 class="pb">3. أسئلة فاينل 2025 مع الإجابة والفخ</h2><table class="q"><tr><th>✓</th><th>#</th><th>Question</th><th>الإجابة · لماذا · ⚠️ الفخ</th><th>النمط</th></tr>' + ''.join(row(q) for q in F) + '</table>')
    B.append('<h2>4. Quiz 1 — Spring 2025</h2><table class="q"><tr><th>✓</th><th>Question</th><th>الإجابة · لماذا</th><th>النمط</th></tr>'
             + ''.join(f'<tr><td class="ck">☐</td><td class="en">{e(q)}</td><td><b class="en" style="font-family:Inter">{a}</b><div class="small">{w}</div></td><td><span class="pt">{p or "—"}</span></td></tr>' for t, q, a, w, p in QZ) + '</table>')
    # 5. mistakes
    B.append('<h2>5. ⚠️ الأخطاء الأكثر احتمالًا (راجعها قبل الدخول)</h2><table class="q">'
             + ''.join(f'<tr><td class="ck">☐</td><td>{a}</td><td>{b}</td></tr>' for a, b in [
               ('Electron capture ↔ beta', 'capture: Z <b>−1</b> · beta: Z <b>+1</b> · الكتلة ثابتة في الاثنين · alpha: Z −2 و A −4'),
               ('3.5 half-lives', 'حسابيًا بين 12.5% و 6.25%، أي ≈ <b>8–9%</b>. ملف 2025 ظلّل 12% ⚠️، فاقرأ الرسم إن وُجد'),
               ('Felsic ↔ mafic', 'Felsic = silica عالية، لزج، <b>انفجاري</b>، بطيء · Mafic = سائل، هادئ، سريع'),
               ('Silica والماء في اللزوجة', 'Silica ↑ = لزوجة ↑ · الماء والغاز والحرارة ↑ = لزوجة ↓'),
               ('المبادئ الأربعة', 'Uniformitarianism = present key to past · Superposition = الأحدث فوق · Original horizontality = أفقي · Cross-cutting = القاطع أحدث'),
               ('Body ↔ surface waves', 'Body (P, S): من البؤرة في كل الاتجاهات وتصل أولًا · Surface: آخر من يصل وأكثر ضررًا'),
               ('Ridge ↔ trench', 'Ridge = إنشاء قشرة · Trench = استهلاكها · الزلازل العميقة = convergent فقط'),
               ('Folds ↔ faults', 'Folds: limb، axial plane، plunge، antiform · Faults: displacement، hanging wall، footwall'),
               ('Hajar Supergroup', 'Carbonate، <b>أثناء</b> انفتاح Tethys · قبله = Pre-Permian · بعد الإزاحة = Tertiary'),
               ('Time scales', 'milliseconds ← <b>billions</b> of years'),
             ]) + '</table>'
             '<div class="small">المصادر: مجلد Drive المشارك (ERSC2101/Exam: Geology_MCQ_Final_Complete، quiz1 spring25، Dr.Amani Notes Chapter 1)، ومحاضرات الدكتورة (التأريخ وعُمان)، وكتاب Tarbuck لسؤال 25. الإجابات مطابقة لبنك الأسئلة حيث تكرر السؤال.</div>')
    bp.render('16_NEW_2025_REVIEW', ''.join(B), '2025 review')

if __name__ == '__main__':
    build()
