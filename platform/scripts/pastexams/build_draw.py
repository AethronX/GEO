# 10 — Drawings the exams ASK you to draw ("Draw ..."), with the original question, a model answer sketch and the labels.
import sys, io, base64, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_pack as bp
from build_pack import e, OUT, source_of
from PIL import Image
CR = OUT / 'crops'
def uri(p, w=1000):
    im = Image.open(p).convert('RGB')
    if im.width > w: im = im.resize((w, int(im.height * w / im.width)))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=74); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
def crop(n): return next(CR.glob(f'{n}_g*.png'))

ST = '<style>.s{stroke:#1d2726;stroke-width:1.6;fill:none}.t{font:9px Inter,sans-serif;fill:#1d2726}.tb{font:bold 9.5px Inter,sans-serif;fill:#0e5a57}.r{font:bold 9px Inter;fill:#c0392b}</style>'
AR = '<defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#c0392b"/></marker></defs>'
def svg(body, vb='0 0 260 170'): return f'<svg viewBox="{vb}" width="100%" style="max-height:62mm;direction:ltr">{ST}{AR}{body}</svg>'
def arrow(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#c0392b" stroke-width="1.8" marker-end="url(#a)"/>'
FW, HW, B1, B2 = '#f3ead3', '#e3ecf6', '#b9a57a', '#8fa9c4'
def fault(normal=True):
    s = ''
    if normal:
        s += f'<polygon points="20,30 110,30 170,150 20,150" fill="{FW}" class="s"/><polygon points="120,50 240,50 240,150 170,150" fill="{HW}" class="s"/>'
        s += f'<polygon points="20,60 125,60 132.5,75 20,75" fill="{B1}"/><polygon points="20,95 142.5,95 150,110 20,110" fill="{B2}"/>'
        s += f'<polygon points="135,80 240,80 240,95 142.5,95" fill="{B1}"/><polygon points="152.5,115 240,115 240,130 160,130" fill="{B2}"/>'
        s += arrow(160, 82, 171, 104) + arrow(128, 118, 117, 96) + arrow(45, 14, 15, 14) + arrow(215, 40, 248, 40)
        s += '<text x="18" y="10" class="r">Tension</text><text x="205" y="34" class="r">Tension</text>'
    else:
        s += f'<polygon points="20,30 110,30 170,150 20,150" fill="{FW}" class="s"/><polygon points="101,12 240,12 240,150 170,150" fill="{HW}" class="s"/>'
        s += f'<polygon points="20,60 125,60 132.5,75 20,75" fill="{B1}"/><polygon points="20,95 142.5,95 150,110 20,110" fill="{B2}"/>'
        s += f'<polygon points="115,40 240,40 240,55 122.5,55" fill="{B1}"/><polygon points="132.5,75 240,75 240,90 140,90" fill="{B2}"/>'
        s += arrow(171, 104, 160, 82) + arrow(117, 96, 128, 118) + arrow(2, 22, 30, 22) + arrow(258, 6, 244, 6)
        s += '<text x="2" y="16" class="r">Compression</text><text x="196" y="5" class="r" text-anchor="end">Compression</text>'
    s += '<line x1="110" y1="30" x2="170" y2="150" stroke="#c0392b" stroke-width="2.2"/>'
    s += '<text x="28" y="145" class="tb">Footwall (FW)</text><text x="180" y="145" class="tb">Hanging wall (HW)</text>'
    s += '<text x="174" y="66" class="t">Fault plane</text><line x1="172" y1="64" x2="134" y2="72" stroke="#1d2726" stroke-width=".7"/>'
    return svg(s, '0 0 260 170' if normal else '0 -12 260 182')
def strike():
    s = f'<rect x="20" y="20" width="220" height="65" fill="{FW}" class="s"/><rect x="20" y="85" width="220" height="65" fill="{HW}" class="s"/>'
    s += '<line x1="20" y1="85" x2="240" y2="85" stroke="#c0392b" stroke-width="2.4"/><line x1="150" y1="20" x2="150" y2="85" stroke="#2e6b2e" stroke-width="4"/><line x1="110" y1="85" x2="110" y2="150" stroke="#2e6b2e" stroke-width="4"/>'
    s += arrow(60, 72, 100, 72) + arrow(200, 98, 160, 98)
    s += '<text x="24" y="32" class="t">MAP VIEW (from above)</text><text x="156" y="40" class="t">fence / stream</text><text x="190" y="82" class="r">Fault</text><text x="20" y="164" class="tb">Right-lateral (dextral): the block across the fault moved to YOUR RIGHT</text>'
    return svg(s)
def graben():
    s = f'<polygon points="20,30 90,30 120,150 20,150" fill="{FW}" class="s"/><polygon points="170,30 240,30 240,150 140,150" fill="{FW}" class="s"/><polygon points="96.25,55 163.75,55 140,150 120,150" fill="{HW}" class="s"/>'
    s += f'<polygon points="20,80 102.5,80 106.25,95 20,95" fill="{B1}"/><polygon points="157.5,80 240,80 240,95 153.75,95" fill="{B1}"/><polygon points="108.75,105 151.25,105 147.5,120 112.5,120" fill="{B1}"/>'
    s += '<line x1="90" y1="30" x2="120" y2="150" stroke="#c0392b" stroke-width="2.2"/><line x1="170" y1="30" x2="140" y2="150" stroke="#c0392b" stroke-width="2.2"/>'
    s += arrow(130, 62, 130, 90) + arrow(40, 18, 10, 18) + arrow(220, 18, 252, 18)
    s += '<text x="112" y="140" class="tb">Graben</text><text x="30" y="60" class="tb">Horst side</text><text x="185" y="60" class="tb">Horst side</text><text x="26" y="12" class="r">Tension</text><text x="200" y="12" class="r">Tension</text><text x="88" y="165" class="t">two normal faults facing each other</text>'
    return svg(s)
def folds():
    p = lambda dy, c: f'<path d="M10 {110+dy} Q45 {50+dy} 80 {110+dy} T150 {110+dy} T220 {110+dy} T250 {80+dy}" stroke="{c}" stroke-width="5" fill="none"/>'
    s = p(-12, B1) + p(0, B2) + p(12, '#c9b98f')
    s += '<line x1="45" y1="45" x2="45" y2="150" stroke="#1d2726" stroke-dasharray="4 3"/><line x1="115" y1="60" x2="115" y2="160" stroke="#1d2726" stroke-dasharray="4 3"/><line x1="185" y1="45" x2="185" y2="150" stroke="#1d2726" stroke-dasharray="4 3"/>'
    s += arrow(46, 30, 183, 30) + '<text x="92" y="26" class="r">wavelength (crest → crest)</text>'
    s += '<text x="2" y="44" class="tb">Anticline ∩ (oldest in core)</text><text x="70" y="172" class="tb">Syncline ∪ (youngest in core)</text><text x="48" y="58" class="t">axial plane</text><text x="62" y="100" class="t">limb</text><text x="196" y="72" class="t">hinge</text>'
    s += '<line x1="228" y1="68" x2="228" y2="128" stroke="#1d2726" stroke-width=".8"/><text x="232" y="100" class="t">amplitude = ½ height</text>'
    return svg(s, '0 0 260 176')
def overfold():
    p = lambda dy, c: f'<path d="M15,{140+dy} C85,{120+dy} 125,{40+dy} 160,{40+dy} C190,{40+dy} 186,{80+dy} 171,{105+dy} C161,{122+dy} 146,{140+dy} 131,{155+dy}" stroke="{c}" stroke-width="5" fill="none"/>'
    s = p(-14, B1) + p(0, B2) + p(14, '#c9b98f')
    s += '<line x1="176" y1="22" x2="116" y2="165" stroke="#1d2726" stroke-dasharray="4 3"/><text x="180" y="26" class="t">axial plane (inclined)</text>'
    s += '<text x="20" y="112" class="tb">normal limb</text><text x="188" y="120" class="tb">overturned limb</text><text x="10" y="183" class="r">both limbs dip in the SAME direction; one limb is past vertical</text>'
    return svg(s, '0 0 260 188')
def pillow():
    def P(x, y): return f'<path d="M{x-30},{y} Q{x-30},{y-30} {x},{y-32} Q{x+30},{y-30} {x+30},{y} Q{x+10},{y+5} {x},{y+18} Q{x-10},{y+5} {x-30},{y} Z" fill="#7d8f8a" stroke="#1d2726" stroke-width="1.3"/>'
    s = ''.join(P(x, 135) for x in (40, 102, 164, 226)) + ''.join(P(x, 100) for x in (71, 133, 195)) + ''.join(P(x, 65) for x in (40, 102, 164, 226))
    s += arrow(275, 150, 275, 30) + '<text x="268" y="24" class="r">UP</text>'
    s += '<text x="5" y="22" class="tb">rounded, convex TOPS</text><text x="96" y="166" class="tb">pointed base (cusp) sags into the gap between the pillows below</text>'
    return svg(s, '0 0 290 172')
def unconf():
    def panel(x0, kind, title):
        cid = f'c{kind}'; w = 120
        s = f'<clipPath id="{cid}"><rect x="{x0}" y="55" width="{w}" height="60"/></clipPath>'
        s += f'<rect x="{x0}" y="20" width="{w}" height="17" fill="{B1}" class="s"/><rect x="{x0}" y="37" width="{w}" height="18" fill="#efe3c4" class="s"/>'
        if kind == 'ang': s += f'<g clip-path="url(#{cid})">' + ''.join(f'<polygon points="{x0+i},55 {x0+i+12},55 {x0+i-28},115 {x0+i-40},115" fill="{B2 if i % 24 == 0 else "#dfe8f1"}"/>' for i in range(-12, 170, 12)) + '</g>'
        elif kind == 'non': s += f'<rect x="{x0}" y="55" width="{w}" height="60" fill="#e9e2ee"/>' + ''.join(f'<text x="{x0+8+(i%6)*19}" y="{68+(i//6)*14}" class="t">+</text>' for i in range(24))
        else: s += f'<rect x="{x0}" y="55" width="{w}" height="20" fill="{B2}"/><rect x="{x0}" y="75" width="{w}" height="20" fill="#dfe8f1"/><rect x="{x0}" y="95" width="{w}" height="20" fill="{B2}"/>'
        s += f'<rect x="{x0}" y="20" width="{w}" height="95" class="s"/><path d="M{x0},55 ' + ' '.join(f'q5,{-4 if j % 2 == 0 else 4} 10,0' for j in range(12)) + '" stroke="#c0392b" stroke-width="2" fill="none"/>'
        s += f'<text x="{x0+w/2}" y="132" class="tb" text-anchor="middle">{title}</text>'
        return s
    s = panel(5, 'ang', 'Angular unconformity') + panel(140, 'non', 'Nonconformity') + panel(275, 'dis', 'Disconformity')
    s += '<text x="65" y="146" class="t" text-anchor="middle">tilted below, flat above</text><text x="200" y="146" class="t" text-anchor="middle">igneous/metamorphic below</text><text x="335" y="146" class="t" text-anchor="middle">parallel sedimentary layers</text>'
    s += '<text x="200" y="10" class="r" text-anchor="middle">red wavy line = erosion surface (time gap)</text>'
    return svg(s, '0 0 400 152')
def quake():
    s = f'<rect x="10" y="40" width="270" height="125" fill="#f3ead3"/><line x1="10" y1="40" x2="280" y2="40" class="s"/>'
    s += '<line x1="70" y1="165" x2="112" y2="80" stroke="#7a5c2e" stroke-width="2"/><text x="40" y="160" class="t">fault plane</text>'
    s += '<circle cx="90" cy="120" r="24" class="s" stroke-dasharray="3 3"/><circle cx="90" cy="120" r="44" class="s" stroke-dasharray="3 3"/>'
    s += '<polygon points="90,112 93,118 100,119 95,124 96,131 90,127 84,131 85,124 80,119 87,118" fill="#c0392b"/>'
    s += '<line x1="90" y1="40" x2="90" y2="112" stroke="#1d2726" stroke-dasharray="5 3"/><line x1="90" y1="120" x2="238" y2="42" stroke="#2f6f9f" stroke-width="1.4"/>'
    s += '<polygon points="236,40 240,30 244,40" fill="#1d2726"/><circle cx="90" cy="40" r="4" fill="#c0392b"/>'
    s += arrow(92, 22, 238, 22) + '<text x="118" y="17" class="r">epicentral distance</text>'
    s += '<text x="70" y="34" class="tb">Epicenter</text><text x="230" y="52" class="tb">Seismic station</text><text x="104" y="126" class="tb">Focus (hypocenter)</text><text x="94" y="80" class="t">focal depth</text><text x="160" y="96" class="t">seismic waves</text>'
    return svg(s, '0 0 290 168')

# (title EN, AR, exam pages [(page, original wording)], final?, sketch, labels to write, one-line rule)
X = [
 ('Normal fault', 'الصدع العادي', [(180, 'E- Draw the following: 1-Normal Fault …'), (198, 'Draw and label simple diagrams: Normal fault …'), (204, 'List the three types of faults and explain two of them (support your answer with diagrams)')], False,
  fault(True), 'fault plane · hanging wall (HW) · footwall (FW) · movement arrows · tension arrows', 'الـ HW (الكتلة فوق مستوى الصدع) ينزل. القوة شد (tension)، والحد متباعد (divergent).'),
 ('Reverse fault', 'الصدع المعكوس', [(180, '2- Reverse Fault'), (198, '… Reverse fault'), (204, '(three types of faults, with diagrams)')], False,
  fault(False), 'fault plane · HW · FW · movement arrows · compression arrows', 'الـ HW يصعد. القوة ضغط (compression)، والحد متقارب (convergent). والـ thrust صدع معكوس بزاوية أقل من 45°.'),
 ('Overfold', 'الطية المقلوبة', [(180, '6- Overfold'), (198, '… Overfold')], False,
  overfold(), 'axial plane (inclined) · normal limb · overturned limb', 'الجناحان يميلان لنفس الاتجاه، وأحدهما تجاوز الوضع الرأسي.'),
 ('Pillow lava (way-up)', 'اللابة الوسائدية', [(11, '10.D) Pillow lava is good indicator for the right way up. Draw a diagram to explain this statement.')], True,
  pillow(), 'convex rounded tops · pointed (cusp) bases · arrow “UP”', 'تتكون عندما تنفجر اللابة تحت الماء. القمة المستديرة تدل على الأعلى، والقاعدة المدببة تملأ الفراغ بين الوسائد تحتها.'),
 ('Strike-slip (dextral) fault', 'الصدع الأفقي اليميني', [(180, '3- Dextral Fault'), (204, '3) Right-lateral fault (third fault type)')], False,
  strike(), 'map view · fault line · offset feature (fence/stream) · opposite arrows', 'حركة أفقية على حد تحويلي (transform). قف على أي كتلة: الكتلة المقابلة تحركت لليمين = dextral.'),
 ('Anticline & syncline', 'الطية المحدبة والمقعرة', [(180, '5- Anticline'), (198, '… Syncline')], False,
  folds(), 'anticline · syncline · limbs · hinge · axial plane · (wavelength, amplitude)', 'Anticline: أقدم الصخور في المركز. Syncline: أحدث الصخور في المركز.'),
 ('Unconformities', 'أنواع عدم التوافق', [(198, '… Angular unconformity; Nonconformity')], False,
  unconf(), 'wavy erosion surface · rock type above and below · name', 'Angular: طبقات مائلة تحت أفقية. Nonconformity: صخر ناري أو متحول تحت رسوبي. Disconformity: طبقات رسوبية متوازية.'),
 ('Graben', 'الأخدود (Graben)', [(180, '4- Graben Structure')], False,
  graben(), 'two normal faults · down-dropped central block · horsts on the sides · tension arrows', 'كتلة هابطة بين صدعين عاديين بسبب الشد. والـ horst كتلة مرتفعة.'),
 ('Earthquake parameters', 'عناصر الزلزال', [(200, 'Q6. Draw a figure with labels showing different earthquake parameters as discussed in the class. List these parameters below. (4 Points)')], False,
  quake(), 'focus · epicenter · focal depth · epicentral distance · seismic station · seismic waves · fault', 'البؤرة داخل الأرض، والمركز السطحي فوقها مباشرة. والمسافة: d = (ts − tp) ÷ (1/Vs − 1/Vp).'),
]

def build():
    bp.CSS += '''.dr{border:1.5px solid #0e5a57;border-radius:10px;padding:6px 10px;margin:0 0 9px;break-inside:avoid}.dr h3{margin:2px 0 3px;border:0}
.q{font-size:10px}.lab{direction:ltr;text-align:left;font-family:Inter;font-size:10.4px;background:#f3f7f6;border-radius:6px;padding:3px 7px;margin:3px 0}
.box{border:1.4px dashed #9cb;border-radius:8px;height:62mm;margin:0 0 6px;position:relative}.box span{position:absolute;top:3px;right:8px;font-size:10px;color:#0e5a57;font-weight:700}
.thumbs{display:flex;flex-wrap:wrap;gap:6px}.thumbs figure{width:48.5%;margin:0}.thumbs img{width:100%;max-height:70mm;object-fit:contain;border:1px solid #cfd8d6}.thumbs figcaption{font-size:9px;text-align:center;font-family:Inter}'''
    rows = []
    for x in X:
        srcs = sorted({source_of(p) for p, _ in x[2]} - {None}); rows.append((x, srcs))
    B = ['<div class="cover"><h1>10 — الرسومات المطلوب رسمها ✏️</h1><div class="sub">كل سؤال في الأوراق السابقة قال «Draw» أو «support your answer with diagrams»: 9 رسومات فقط. لكل رسمة: نص السؤال الأصلي، ورسم نموذجي للإجابة، وما يجب أن تكتبه عليها.</div>'
         '<table><tr><th>#</th><th>الرسمة</th><th>طُلبت في</th><th>اختبارات</th></tr>' + ''.join(
             f'<tr><td>{i}</td><td>{x[1]} <span class="small en">{x[0]}</span>{" <b>(الفاينل المكتوب)</b>" if x[3] else ""}</td><td class="en">{", ".join("g%03d" % p for p, _ in x[2])}</td><td>{len(s)}</td></tr>' for i, (x, s) in enumerate(rows, 1)) + '</table>'
         '<div class="ok"><b>طريقة المذاكرة (45 دقيقة):</b> انظر للرسم النموذجي 30 ثانية، ثم ارسمه من الذاكرة في المربعات الفارغة آخر الملف، ثم قارن. كل رسمة تأخذ أقل من دقيقتين في الاختبار.</div>'
         '<div class="note">الرسومات النموذجية من إعدادي لتوضيح الإجابة، وليست من أوراق الاختبار. الأسئلة الأصلية مصوّرة في الصفحة التالية.</div></div>']
    B.append('<h2>الأسئلة الأصلية (صور من الأوراق)</h2><div class="thumbs">' + ''.join(
        f'<figure><img src="{uri(crop(c))}"><figcaption>{c} · page {crop(c).stem.split("_")[1]} · {cap}</figcaption></figure>' for c, cap in
        [('c19', 'Quiz 2: E- Draw 6 structures'), ('c18', 'Written test: draw & label 6 diagrams (student answers)'), ('c12', 'Final Q10.D: pillow lava'),
         ('d06', 'Quiz: three fault types with diagrams'), ('d05', 'Test 2: earthquake parameters figure')]) + '</div>'
        '<div class="small">الرسومات داخل الصور إجابات طلاب، وقد تكون خاطئة. اعتمد الرسم النموذجي.</div>')
    for i, (x, srcs) in enumerate(rows, 1):
        en, ar, ex, fin, sk, labels, rule = x
        B.append(f'<div class="dr"><h3>{i}. {ar} <span class="en" style="font-weight:400">· {en}</span>{" · <b style=color:#c0392b>الفاينل المكتوب</b>" if fin else ""}</h3>'
                 + ''.join(f'<div class="q en"><span class="pg">g{p:03d} · {e(source_of(p))}</span> — {e(t)}</div>' for p, t in ex)
                 + sk + f'<div class="lab"><b>Write on it:</b> {e(labels)}</div><div class="ans">💡 {e(rule)}</div></div>')
    B.append('<h2 class="pb">✍️ ارسم من الذاكرة</h2>' + ''.join(f'<div class="box"><span>{i}. {x[1]} · {x[0]}</span></div>' for i, (x, _) in enumerate(rows, 1)))
    bp.render('10_DRAW_THESE', ''.join(B), 'Drawings you must be able to draw')

if __name__ == '__main__':
    build()
