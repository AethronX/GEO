# 11 — one-page simplified sheet: where volcanoes form (plate settings), with exam questions from the bank.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_pack as bp

def sketch():
    s = '<svg viewBox="0 0 620 230" width="100%" style="direction:ltr;max-height:80mm"><defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#1d2726"/></marker></defs>'
    s += '<style>.t{font:9px Inter,sans-serif;fill:#1d2726}.b{font:bold 10px Inter,sans-serif;fill:#0e5a57}.r{font:bold 13px Inter;fill:#c0392b}</style>'
    s += '<rect x="0" y="0" width="620" height="230" fill="#f6efe2"/>'                       # mantle
    s += '<rect x="0" y="40" width="372" height="22" fill="#cfe3f3"/>'                       # ocean water
    s += '<polygon points="0,62 82,62 82,84 0,84" fill="#7d8f8a"/><polygon points="98,62 372,62 372,84 98,84" fill="#7d8f8a"/>'  # oceanic plates
    s += '<polygon points="372,62 380,70 560,215 535,222 362,84" fill="#7d8f8a"/>'          # subducting slab
    s += '<polygon points="378,40 620,40 620,120 470,120 385,62" fill="#d9c49a"/>'          # continent
    s += '<polygon points="415,40 440,10 465,40" fill="#b9a57a" stroke="#1d2726" stroke-width=".8"/>'  # Andes volcano
    s += '<path d="M90,150 Q80,110 90,62" stroke="#e4572e" stroke-width="10" fill="none" opacity=".85"/>'  # ridge magma
    s += '<path d="M455,150 Q445,90 440,14" stroke="#e4572e" stroke-width="6" fill="none" opacity=".85"/><ellipse cx="458" cy="152" rx="14" ry="8" fill="#e4572e"/>'
    s += '<path d="M240,230 L240,62" stroke="#e4572e" stroke-width="14" fill="none" opacity=".8"/><polygon points="222,40 240,20 258,40" fill="#7d8f8a" stroke="#1d2726" stroke-width=".8"/>'  # plume + Hawaii
    s += '<polygon points="282,40 294,30 306,40" fill="#9aa8a4"/><polygon points="322,48 332,42 342,48" fill="#9aa8a4"/>'  # older islands
    s += '<line x1="60" y1="74" x2="20" y2="74" stroke="#1d2726" stroke-width="1.6" marker-end="url(#a)"/><line x1="120" y1="74" x2="200" y2="74" stroke="#1d2726" stroke-width="1.6" marker-end="url(#a)"/>'
    s += '<line x1="270" y1="74" x2="350" y2="74" stroke="#1d2726" stroke-width="1.6" marker-end="url(#a)"/>'
    s += '<text x="78" y="32" class="r">A</text><text x="430" y="8" class="r" dy="-0">B</text><text x="234" y="14" class="r">C</text>'
    s += '<text x="18" y="100" class="b">Spreading ridge</text><text x="18" y="112" class="t">plates move APART (divergent)</text><text x="18" y="124" class="t">Mid-Atlantic ridge · African Rift</text>'
    s += '<text x="254" y="180" class="b">Hot spot (mantle plume)</text><text x="254" y="192" class="t">inside the plate: Hawaii · Yellowstone</text>'
    s += '<text x="272" y="28" class="t">older islands →</text><text x="282" y="96" class="t">plate moves →</text>'
    s += '<text x="368" y="57" class="t" text-anchor="end">trench</text><text x="345" y="130" class="b">Subduction</text><text x="345" y="142" class="t">oceanic plate goes BENEATH</text><text x="345" y="154" class="t">Andes · Aleutian Is.</text>'
    s += '<text x="478" y="160" class="t">melting (water from slab)</text><text x="520" y="70" class="b">Continent</text><text x="5" y="225" class="t">Mantle</text>'
    return s + '</svg>'

ROWS = [
 ('A', 'Spreading center', 'Apart = تتباعد', 'متباعد (divergent)', 'Mid-Atlantic ridge', 'African Rift zone', 'basaltic (سائلة، سيليكا قليلة)', 'هادئ: fissure eruptions و pillow lava تحت الماء'),
 ('B', 'Subduction zone', 'Beneath = تنزل تحت', 'متقارب (convergent)', 'Aleutian Islands (island arc)', 'Andes (محيطي–قاري)', 'andesitic (لزجة، سيليكا متوسطة)', 'عنيف: composite / strato volcano'),
 ('C', 'Intraplate (hot spot)', 'Center = وسط الصفيحة', 'لا يوجد حد: mantle plume', 'Hawaii', 'Yellowstone', 'Hawaii: basaltic', 'Hawaii: shield volcano (منحدر لطيف)'),
]
QS = [
 ('T/F', 'The Hawaiian Islands formed on top of a hot spot.', 'TRUE', '5 مصادر + فاينل 2020'),
 ('MCQ', 'Mauna Loa (Hawaii) volcano profile is …', 'shield volcano, non-viscous (basaltic) magma', '5 مصادر + الفاينل'),
 ('MCQ', 'The Andes formed due to …', 'subduction of an oceanic plate (Nazca) beneath South America', 'الفاينل + الميدتيرم'),
 ('MCQ', 'Which is NOT associated with convergent boundaries?', 'MOR و rifting (هذه للمتباعد). الخنادق للمتقارب.', 'فاينلين'),
 ('Short', 'What is meant by intraplate volcanism? Give an example. (4 pts)', 'نشاط بركاني داخل الصفيحة بعيدًا عن الحدود، سببه hot spot / mantle plume. مثال: Hawaii', 'اختبار مكتوب'),
]

def build():
    bp.CSS += '''.vt{width:100%;border-collapse:collapse;font-size:10px;margin:4px 0}.vt th{background:#0e5a57;color:#fff;padding:3px 4px}.vt td{border:1px solid #cfd8d6;padding:3px 4px;vertical-align:top}
.vt td.L{font:bold 16px Inter;color:#c0392b;text-align:center}.qq td{font-size:9.6px}.mn{font-size:12px;text-align:center;background:#0e5a57;color:#fff;border-radius:8px;padding:5px;margin:5px 0}
h1{margin:0 0 2px}.cap{font-size:9px;color:#5b6866;text-align:center;margin:1px 0 4px}'''
    B = ['<h1>🌋 أين تتكون البراكين؟ ثلاثة أماكن فقط: A و B و C</h1>',
         '<div class="sub">شرح مبسط لشكل «Volcanism and plate settings» (Figure Atlas، Topics 6–13)</div>',
         sketch(), '<div class="cap">رسم توضيحي مبسط من إعدادي، وليس من الشكل الأصلي.</div>',
         '<div class="mn">🔑 الحروف نفسها التي في الشكل: <b>A</b>part تتباعد · <b>B</b>eneath تنزل تحت · <b>C</b>enter وسط الصفيحة</div>',
         '<table class="vt"><tr><th></th><th>النوع</th><th>الحد</th><th>مثال محيطي</th><th>مثال قاري</th><th>الصهارة</th><th>شكل الثوران</th></tr>' + ''.join(
             f'<tr><td class="L">{l}</td><td><b class="en">{n}</b><br><span class="small">{m}</span></td><td>{b}</td><td class="en">{o}</td><td class="en">{c}</td><td>{mg}</td><td>{er}</td></tr>' for l, n, m, b, o, c, mg, er in ROWS) + '</table>',
         '<div class="note"><b>⚠️ الفخاخ:</b> (1) Hawaii <b>ليست</b> على حد صفائح، بل داخل الـ Pacific plate فوق hot spot. '
         '(2) النقطة الساخنة ثابتة والصفيحة تتحرك، فالجزر الأبعد عنها أقدم. (3) الخنادق (trenches) في الحد <b>المتقارب</b> فقط. '
         '(4) الحد المتباعد يعطي صهارة basaltic، ومناطق الاندساس تعطي andesitic.</div>',
         '<h2 style="margin:6px 0 3px">📝 كيف جاء في الاختبارات (من بنك الأسئلة)</h2><table class="vt qq"><tr><th>النوع</th><th>السؤال</th><th>الإجابة</th><th>جاء في</th></tr>' + ''.join(
             f'<tr><td>{t}</td><td class="en">{q}</td><td><b>{a}</b></td><td class="small">{w}</td></tr>' for t, q, a, w in QS) + '</table>',
         '<div class="ok"><b>✍️ اختبر نفسك (دقيقتان):</b> غطِّ الجدول، وارسم الخط الذي فوقه، وضع عليه A و B و C ومثالًا لكل واحد ونوع الصهارة.</div>']
    bp.render('11_VOLCANISM_ONE_PAGE', ''.join(B), 'Volcanism & plate settings, one page')

if __name__ == '__main__':
    build()
