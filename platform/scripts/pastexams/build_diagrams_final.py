# 09 — Final-focused diagrams: only what the written final (FIN-W) and Final 2020 asked, ordered by marks. Short and to the point.
import sys, io, base64, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_pack as bp
from build_pack import FAM, e, OUT
from PIL import Image
D = {f['id']: f for f in FAM}
CR, LS, LF = OUT / 'crops', OUT / 'lecture_slides', OUT / 'lab_figs'
def uri(p, w=1100):
    im = Image.open(p).convert('RGB')
    if im.width > w: im = im.resize((w, int(im.height * w / im.width)))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=74); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
def crop(n): return next(CR.glob(f'{n}_g*.png'))
NV = ' <span class="tag nv">NEEDS VERIFICATION</span>'

# (title, marks line, exam crop(s), doctor's figure(s) [(path, caption)], answer rows [(label, answer, verify)], trap)
S = [
 ('Q4 — الجداول: الصهارة، الحبيبات، الصلادة', 'الفاينل المكتوب Q4 = 23 درجة (g006–g007)', ['c06'],
  [(LS / 'T7_slide23.jpg', 'Topic 7 Igneous · slide 23'), (LS / 'T9_slide17.jpg', 'Topic 9 Sedimentary · slide 17')],
  [('4.A Magma table', '>65% felsic (granitic): rhyolite / granite · 55–65% intermediate (andesitic): andesite / diorite · 45–55% mafic (basaltic): basalt / gabbro', False),
   ('4.B Grain size', '>2 mm gravel → conglomerate (rounded) / breccia (angular) · 1/16–2 mm sand → sandstone · 1/256–1/16 mm silt → siltstone · <1/256 mm clay → shale', False),
   ('4.C Hardness', D['T6-07']['answer'], False)],
  'البركاني والجوفي من نفس التركيب يكونان في نفس الصف: andesite ↔ diorite. ورتّب الصلادة من الأقسى كما يطلب السؤال.'),
 ('Q9 — التورّق، المجموعة الشمسية، منحنى التحلل', 'الفاينل المكتوب Q9 = 14 درجة (g010–g011)', ['c11'],
  [(LS / 'T10_slide20.jpg', 'Topic 10 Metamorphic · slide 20'), (LF / 'lab10_fig3_decay.jpg', 'Lab 10 Dating · Fig. 3')],
  [('9.A Foliation', 'Parallel (planar) alignment of platy minerals (micas) or banding, caused by recrystallization under differential (directed) stress. Draw: random minerals → aligned perpendicular to the stress arrows.', False),
   ('9.B Solar system', 'Mercury, Venus, Earth, Mars (terrestrial: small, rocky, dense) · asteroid belt · Jupiter, Saturn, Uranus, Neptune (Jovian: large, gaseous, low density)', False),
   ('9.C Decay curve', 'Half-life = time at 50% parent. Age after n half-lives = n × HL. Parent falls by half each HL, daughter rises (parent + daughter = constant). ' + D['T13-02']['answer'], True)],
  'التورق سببه الضغط الموجّه وليس التجوية والتعرية، وهذا خطأ طالب في نفس الورقة.'),
 ('Q5 — الطيات والصدوع', 'الفاينل المكتوب Q5 = 11 درجة (g007–g008) + سؤال اختيار: طريق نزوى (g005)', ['c07', 'c03'], [],
  [('Fold', 'Wavelength = crest → crest · Amplitude = ½ × crest-to-trough height · Anticline: oldest rocks in the core · Syncline: youngest in the core · Label limbs, hinge, axial plane', False),
   ('Fault', 'Find the hanging wall (block above the fault plane). HW down = NORMAL (tension, divergent) · HW up = REVERSE (compression, convergent) · thrust = low-angle reverse · strike-slip = horizontal', False),
   ('Nizwa road cut (g005)', D['T4-02']['answer'], False)],
  'السعة نصف الارتفاع وليست الارتفاع كله. وطريق نزوى صدع normal، والطالب كتب reverse وخسر الدرجة.'),
 ('Q10 — عمود عُمان والأفيوليت', 'الفاينل المكتوب Q10 = 10 درجات (g011) + فاينل 2020 (g076)', ['c12'], [],
  [('Supersequences', D['T14-01']['answer'], True), ('Ophiolite (bottom → top)', D['T14-04']['answer'], False), ('Pillow lava', D['T14-05']['answer'], False)],
  'رتّب الأفيوليت من الأسفل للأعلى. والأفيوليت فوق Hawasina وليس تحتها.'),
 ('Q6 — رسم سرعات P و S', 'الفاينل المكتوب Q6 = 7 درجات (g008) + سؤال منطقة الظل (g004)', ['c08'], [],
  [('Labels', D['T5-12']['answer'], False), ('Shadow zone (g004)', D['T5-05']['answer'], True)],
  'اختفاء S عند 2900 km يعني أن اللب الخارجي سائل.'),
 ('Q7 — المقطع الجيولوجي والأعمار', 'الفاينل المكتوب Q7 = 6 درجات (g009) + سؤال اختيار: رسم عظام الديناصور (g004)', ['c09', 'c01'],
  [(LF / 'lab10_fig2_unconformities.jpg', 'Lab 10 Dating · Fig. 2')],
  [('Rules', 'Bottom = oldest · a dike/fault is younger than what it cuts · a layer is younger than the lava under it and older than the dike that cuts it · write the age as “younger than … and older than …”', False),
   ('Q7 (g009)', D['T12-05']['answer'], True), ('Dinosaur bones (g004)', D['T12-04']['answer'], True)],
  'اكتب العمر بين رقمين («أصغر من … وأكبر من …»)، وتأكد أن الجسمين يتلامسان قبل أن تحكم بالقطع.'),
 ('دورة الصخور (خارج الفاينل المكتوب، لكنها تكررت 3 مرات مصححة)', 'اختبارات أونلاين g164، g165، g172 + اختبار مكتوب g196', ['d03'],
  [(LS / 'T9_slide03.jpg', 'Topic 9 Sedimentary · slide 3')],
  [('Paths', 'igneous → sediments = uplift, weathering & erosion, deposition (g164 ✓) · sediments → sedimentary = burial & lithification · sedimentary → metamorphic = heat & pressure (g172 ✓) · metamorphic → magma = melting · magma → igneous = cooling & crystallization', False)],
  'اقرأ اتجاه السهم قبل الاختيار.'),
 ('مخطط ريختر (فاينل 2020)', 'فاينل 2020 أونلاين g067 + أونلاين g223', ['c14'], [],
  [('Nomogram', 'Straight line from distance to amplitude, then read M on the middle scale → ' + D['T5-09']['answer'], True)],
  'كل درجة ريختر = 10 أضعاف السعة ≈ 32 ضعف الطاقة.'),
]

def build():
    bp.CSS += '''.g2{display:flex;gap:6px}.g2 figure{width:49%;margin:0}figure{margin:4px 0;break-inside:avoid}
figure img{max-width:100%;max-height:88mm;display:block;margin:0 auto;border:1px solid #cfd8d6;border-radius:4px}figcaption{font-size:9px;color:#45605c;text-align:center;font-family:Inter}
.sec{break-before:page}.k td:first-child{width:22%;font-weight:700;color:#0e5a57}.k td{direction:ltr;text-align:left;font-family:Inter;font-size:10.8px}'''
    B = ['''<div class="cover"><h1>09 — رسومات الفاينل فقط 🎯</h1>
<div class="sub">فقط الرسومات التي جاءت في ورقة الفاينل المكتوبة وفاينل 2020، مرتبة من الأعلى درجات إلى الأقل. لكل رسمة: صورة السؤال الأصلي، والإجابة، والفخ.</div>
<table><tr><th>#</th><th>القسم</th><th>الدرجات</th></tr>''' + ''.join(f'<tr><td>{i}</td><td>{t}</td><td>{m}</td></tr>' for i, (t, m, *_ ) in enumerate(S, 1)) + '''</table>
<div class="ok"><b>طريقة المذاكرة (10 دقائق لكل قسم):</b> انظر لصورة السؤال، وغطِّ الإجابة، وارسم أو أجب على ورقة، ثم قارن.</div>
<div class="small">الصور قصّ حقيقي من الأوراق الأصلية (الكتابة اليدوية للطلاب) ومن محاضرات الدكتورة ومعاملها. ⚠ = NEEDS VERIFICATION. حُذف كل ما لم يأتِ في الفاينل.</div></div>''']
    for i, (t, m, crops, figs, ans, trap) in enumerate(S, 1):
        h = [f'<div class="sec"><h2>{i}. {t}</h2><div class="small">📌 {m}</div>']
        h += [f'<figure><img src="{uri(crop(c))}"><figcaption>{c} · page {crop(c).stem.split("_")[1]}</figcaption></figure>' for c in crops]
        h.append('<h3>✅ الإجابة</h3><table class="k">' + ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}{NV if v else ""}</td></tr>' for a, b, v in ans) + '</table>')
        h.append(f'<div class="ans"><b>⚠️ فخ:</b> {e(trap)}</div>')
        if figs: h.append('<h3>📘 من مواد الدكتورة</h3><div class="g2">' + ''.join(f'<figure><img src="{uri(p, 900)}"><figcaption>{c}</figcaption></figure>' for p, c in figs) + '</div>')
        B.append(''.join(h) + '</div>')
    bp.render('09_DIAGRAMS_FINAL_ONLY', ''.join(B), 'Final Diagrams Only')

if __name__ == '__main__':
    build()
