# 09 — Diagrams by priority: exam crops + the doctor's lecture slides + lab figures, with evidence and answer keys.
import sys, io, base64, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_pack as bp
from build_pack import FAM, e, source_of, FINALS, TAR, TN, OUT
from PIL import Image
D = {f['id']: f for f in FAM}
CR = OUT / 'crops'; LS = OUT / 'lecture_slides'; LF = OUT / 'lab_figs'
LECT = {'T6': 'Topic 6 Minerals', 'T7': 'Topic 7 Igneous Rocks', 'T9': 'Topic 9 (file Topic_10) Sedimentary', 'T10': 'Topic 10 (file Topic11) Metamorphic'}

def uri(path, jpeg=True):
    im = Image.open(path).convert('RGB'); b = io.BytesIO(); im.save(b, 'JPEG', quality=88)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
def crop_path(n): return next(CR.glob(f'{n}_g*.png'))

# (id, EN, AR, topic, exam diagram pages [(page, what)], families, lecture slides, lab figs, crops, draw/label list, trap)
X = [
 ('rock', 'Rock cycle', 'دورة الصخور', 3,
  [(164, 'path B on the cycle (graded ✓)'), (165, 'path A on the cycle (graded ✓)'), (172, 'path C (graded ✓)'), (196, 'complete the rock cycle (written)')],
  ['T3-08'], ['T9_slide03'], [], ['c15', 'c16', 'd03', 'c17'],
  ['Magma → (cooling & crystallization) → Igneous rock', 'Igneous → (uplift, weathering, erosion, transport, deposition) → Sediments',
   'Sediments → (burial, compaction & cementation = lithification) → Sedimentary rock', 'Sedimentary / Igneous → (heat & pressure) → Metamorphic rock',
   'Metamorphic → (melting) → Magma', 'Shortcuts: any rock can be uplifted & weathered → sediments; any rock can melt → magma'],
  'السهم من sedimentary إلى metamorphic = heat & pressure (g172)، ومن igneous إلى sediments = uplift, weathering, erosion, deposition (g164). اقرأ اتجاه السهم قبل الاختيار.'),
 ('xsec', 'Geological cross-section & relative dating', 'المقطع الجيولوجي والتأريخ النسبي', 12,
  [(9, 'Q7 cross-section with dated lava/dikes (6 pts)'), (4, 'Q12 dinosaur-bones sketch: closest age estimate'), (5, 'Q17 relative-dating principle'),
   (26, 'block diagram: which cross-cutting statements are correct'), (197, 'oldest / youngest unit'), (198, 'draw & label unconformities'), (180, 'list principles; tilting = angular unconformity')],
  ['T12-05', 'T12-04', 'T12-10', 'T12-11', 'T12-06', 'T12-03'], [], ['lab10_fig1_principles', 'lab10_fig2_unconformities', 'lab10_partI_cross_sections'],
  ['c09', 'c01', 'd01', 'd04', 'c03'],
  ['Superposition: bottom = oldest', 'Original horizontality: tilted/folded beds were deformed AFTER deposition', 'Cross-cutting: a dike/fault is YOUNGER than what it cuts',
   'Inclusions: fragments are OLDER than the rock containing them', 'Unconformity = wavy line: angular (tilted below, flat above) · disconformity (parallel sedimentary) · nonconformity (igneous/metamorphic below sedimentary)',
   'Age bracketing: a layer is younger than the dated body BELOW it / that it sits on, and older than the dated body that CUTS it'],
  'الحكم بالقطع يصح فقط إذا تلامس الجسمان فعلًا (g026). وفي حساب العمر اكتب «أصغر من … وأكبر من …» بالأرقام.'),
 ('fault', 'Faults: normal, reverse, strike-slip, graben', 'الصدوع', 4,
  [(5, 'Nizwa road-cut: name the fault'), (8, 'Q5.C label fault blocks & name the fault'), (165, 'which block is the footwall (graded ✓)'),
   (170, 'offset row of bamboo (graded ✓)'), (180, 'draw normal, reverse, dextral fault, graben'), (198, 'draw & label structures'), (204, 'list 3 fault types with diagrams')],
  ['T4-02', 'T4-13', 'T4-14', 'T4-12', 'T4-01', 'T4-07'], [], [], ['c03', 'c08', 'c16', 'd02', 'd06', 'c19', 'c18'],
  ['Label: fault plane, hanging wall (HW, block above the plane), footwall (FW), arrows of movement', 'Normal: HW moves DOWN · tension · divergent boundary',
   'Reverse: HW moves UP · compression · convergent boundary; thrust = low-angle (<45°) reverse', 'Strike-slip: horizontal movement · transform boundary; right-lateral (dextral) = the block opposite you moves to your right',
   'Graben: block dropped down between two normal faults · Horst: block left up between them', 'Listric fault = curved fault plane'],
  'حدّد الـ hanging wall أولًا (الكتلة فوق مستوى الصدع)، ثم انظر: هل نزلت أم صعدت؟ في ورقة الفاينل كتب الطالب reverse لطريق نزوى، والجواب normal (g005).'),
 ('fold', 'Folds: anticline, syncline, amplitude & wavelength', 'الطيات', 4,
  [(7, 'Q5.A–B wavelength & amplitude from a fold sketch'), (33, 'oldest rock in the core → anticline'), (196, 'what situation: folds + fault'),
   (198, 'draw overfold / anticline'), (204, 'youngest rocks in the core → syncline'), (197, 'which indicates compression → anticlines')],
  ['T4-03', 'T4-06', 'T4-13'], [], [], ['c07', 'c17', 'c18'],
  ['Anticline: arch (∩), OLDEST rocks in the core · Syncline: trough (∪), YOUNGEST in the core', 'Label: limbs, hinge (line), axial plane, crest, trough',
   'Wavelength = crest → crest (or trough → trough) · Amplitude = ½ × (crest → trough height)', 'Overturned: both limbs dip the same way, one past vertical · Recumbent: axial plane ~horizontal',
   'Plunging: hinge tilted · Dome = oldest in centre · Basin = youngest in centre', 'Folds form by compression (convergent)'],
  'السعة (amplitude) نصف المسافة الرأسية بين القمة والقاع، وليست المسافة كلها.'),
 ('oman', 'Oman tectono-stratigraphy, ophiolite column, pillow lava', 'عمود عُمان والأفيوليت', 14,
  [(11, 'Q10 (10 pts): supersequences, ophiolite order, draw pillow lava'), (76, 'Final 2020: supersequences'), (252, '(copy of Q10)')],
  ['T14-01', 'T14-04', 'T14-05'], [], [], ['c12'],
  ['C = Tertiary (top) · B = Hawasina + metamorphic sole + Semail ophiolite on top · A = Hajar Supergroup over pre-Permian basement',
   'Ophiolite bottom → top: peridotite (harzburgite) → Moho → layered gabbro → sheeted dykes → pillow lavas → chert / pelagic sediments',
   'Pillow lava: rounded convex TOPS, flat or pointed BASES that sag into the gaps of the pillows below → shows way-up'],
  'رتّب الأفيوليت من الأسفل للأعلى، والطالب في الورقة رتّبه بالعكس. والـ Hawasina تحت الأفيوليت وليست فوقه.'),
 ('decay', 'Decay curve & half-life graph', 'منحنى التحلل وعمر النصف', 13,
  [(10, 'Q9.C read half-life & age from the graph'), (11, '(continued)'), (252, '(copy)')],
  ['T13-02', 'T13-01'], [], ['lab10_fig3_decay', 'lab10_partII_DP_graph'], ['c11'],
  ['Read the time where parent = 50% → half-life', 'After n half-lives: parent = (½)ⁿ → 50%, 25%, 12.5%, 6.25%', 'Age = n × half-life',
   'Parent curve falls, daughter curve rises; they cross at 1 half-life (50/50)', 'Parent : daughter 1:1 → n=1 · 1:3 → n=2 · 1:7 → n=3 · 1:15 → n=4'],
  'النسبة 1:7 تعني أن الباقي 1/8، أي 3 أعمار نصف وليس 7.'),
 ('pswave', 'P & S velocity–depth graph and shadow zone', 'رسم سرعات P و S ومنطقة الظل', 5,
  [(8, 'Q6 (7 pts): label the velocity–depth graph'), (4, 'Q16 station at 103°–142° records …')],
  ['T5-12', 'T5-05'], [], [], ['c08', 'c02'],
  ['0–100 km lithosphere · ~100–250 km asthenosphere (low-velocity zone)', '~2900 km core–mantle boundary: S-waves STOP, P-waves slow down → outer core is liquid',
   '~5150 km inner core boundary: P speeds up → inner core solid', 'P shadow zone 103°–142° · S shadow zone 103°–180°'],
  'في منطقة 103°–142° لا تصل P ولا S مباشرة. والجواب في ورقة الفاينل «No waves»، وليس «Only S».'),
 ('quake', 'Earthquake parameters figure & S–P location', 'عناصر الزلزال وحساب المسافة', 5,
  [(200, 'Q6 draw & label focus, epicentre, epicentral distance, focal depth (4 pts); Q7 S–P calculation (5 pts)')],
  ['T5-13', 'T5-07', 'T5-10'], [], ['lab5_earthquakes_seismogram', 'lab5_earthquakes_SP_method'], ['d05'],
  ['Label: focus (hypocentre, inside the Earth) · epicentre (point on the surface above it) · focal depth (focus → epicentre) · epicentral distance (epicentre → station) · seismic station · seismic waves',
   'd = (ts − tp) ÷ (1/Vs − 1/Vp)', 't0 = tp − d/Vp', 'At least 3 stations → circles → epicentre (triangulation)'],
  'وقت الحدوث يُكتب ساعة ودقائق (07 h 47.7 min). المسافة من فرق الوقت وليس من وقت وصول P وحده.'),
 ('nomo', 'Richter nomogram', 'مخطط ريختر', 5,
  [(67, 'Final 2020: read magnitude from distance & amplitude'), (223, 'online: same nomogram')],
  ['T5-09'], [], [], ['c14'],
  ['Join distance (or S–P time) on the left scale with amplitude on the right scale by a straight line', 'Read magnitude where the line crosses the middle scale',
   '+1 magnitude = 10× amplitude ≈ 32× energy'],
  'المسطرة يجب أن تمر على الرقمين بالضبط. ولا تخلط بين 10 أضعاف السعة و32 ضعف الطاقة.'),
 ('magma', 'Igneous classification chart (magma table)', 'جدول تصنيف الصخور النارية', 7,
  [(6, 'Q4.A complete the magma-type table (part of Q4, 23 pts)')],
  ['T7-02'], ['T7_slide23', 'T7_slide19', 'T7_slide04', 'T7_slide07'], [], ['c06'],
  ['>65% SiO₂ felsic (granitic): rhyolite / granite', '55–65% intermediate (andesitic): andesite / diorite', '45–55% mafic (basaltic): basalt / gabbro',
   '<45% ultramafic: komatiite / peridotite', 'Extrusive (volcanic) = fine-grained, aphanitic · Intrusive (plutonic) = coarse, phaneritic'],
  'الصخر البركاني في عمود والجوفي في عمود آخر بنفس التركيب: andesite ↔ diorite وليس granite.'),
 ('grain', 'Grain-size table of clastic sediments', 'جدول حجم الحبيبات', 9,
  [(6, 'Q4.B complete the grain-size table (part of Q4, 23 pts)')],
  ['T9-02'], ['T9_slide16', 'T9_slide17', 'T9_slide53'], [], ['c06'],
  ['> 2 mm gravel → conglomerate (rounded) / breccia (angular)', '1/16 – 2 mm sand → sandstone', '1/256 – 1/16 mm (0.004–0.062) silt → siltstone',
   '< 1/256 mm (0.004) clay → shale (fissile) / claystone / mudstone'],
  'الحدود: 2 mm، و1/16 mm، و1/256 mm. الحصى المستدير يعطي conglomerate، والزاوي يعطي breccia.'),
 ('foli', 'Foliation', 'التورّق (Foliation)', 10,
  [(10, 'Q9.A define foliation and explain how it develops')],
  ['T10-04', 'T10-01'], ['T10_slide18', 'T10_slide20', 'T10_slide26', 'T10_slide27'], [], ['c11'],
  ['Draw: random platy minerals → under differential (directed) stress → minerals rotate/recrystallize PERPENDICULAR to the stress', 'Shale → slate (slaty cleavage) → phyllite → schist (schistosity) → gneiss (banding)',
   'Crystal size and foliation coarseness increase with grade'],
  'التورق لا يحدث بالتجوية والتعرية، فهذا خطأ طالب في ورقة الفاينل (g010). السبب الضغط الموجّه.'),
 ('solar', 'Solar system diagram', 'المجموعة الشمسية', 1,
  [(10, 'Q9.B label the planets on the diagram')], ['T1-04'], [], [], ['c11'],
  ['Sun → Mercury → Venus → Earth → Mars → (asteroid belt) → Jupiter → Saturn → Uranus → Neptune', 'Inner terrestrial: small, rocky, dense · Outer Jovian: large, gaseous, low density'],
  'الكواكب الداخلية أصغر وأكثف (عبارة «أكبر» = False).'),
 ('mohs', 'Mohs hardness scale', 'مقياس موس للصلادة', 6,
  [(7, 'Q4.C arrange hardest → softest; which can a fingernail scratch')], ['T6-07'], ['T6_slide34', 'T6_slide35'], [], ['c07'],
  ['1 Talc · 2 Gypsum · 3 Calcite · 4 Fluorite · 5 Apatite · 6 Orthoclase · 7 Quartz · 8 Topaz · 9 Corundum · 10 Diamond', 'Fingernail ≈ 2.5 · copper coin ≈ 3.5 · glass ≈ 5.5'],
  'رتّب بالاتجاه الذي يطلبه السؤال (الأقسى أولًا).'),
 ('volc', 'Volcano profiles', 'أشكال البراكين', 8,
  [(5, 'Mauna Loa: broad gentle profile → shield'), (6, 'Kilauea → shield')], ['T8-01'], [], [], ['c04', 'c05'],
  ['Shield: broad, gentle slopes, basaltic fluid lava (Hawaii: Mauna Loa, Kilauea)', 'Composite (strato): steep, layered lava + ash, andesitic, explosive', 'Cinder cone: small, steep, pyroclastic'],
  'Kilauea بركان shield وليس stratovolcano، وهذا خطأ طالب في ورقة الفاينل.'),
 ('bowen', 'Bowen’s reaction series', 'سلسلة بوين', 7,
  [], ['T7-06'], ['T7_slide36', 'T7_slide38'], [], [],
  ['Discontinuous branch: olivine → pyroxene → amphibole → biotite', 'Continuous branch: Ca-plagioclase → Na-plagioclase', 'Last: K-feldspar → muscovite → quartz',
   'High temperature = mafic (basalt) · low temperature = felsic (granite)'],
  'أول معدن في الفرع المستمر هو Ca-plagioclase، وأول معدن في الفرع المتقطع هو olivine، وآخر معدن quartz.'),
 ('meta', 'Contact metamorphism & metamorphic grade', 'التحول التماسي ودرجة التحول', 10,
  [], ['T10-02', 'T10-01'], ['T10_slide50', 'T10_slide51', 'T10_slide54', 'T10_slide56', 'T10_slide06'], [], [],
  ['Contact: around an intrusion, heat → aureole → hornfels (non-foliated)', 'Regional: heat + directed pressure, mountain building → foliated rocks',
   'Grade with depth: slate → phyllite → schist → gneiss', 'Index minerals: chlorite (low) → garnet → staurolite → sillimanite (high)'],
  'التحول التماسي يعطي صخورًا غير متورقة (hornfels)، والإقليمي يعطي صخورًا متورقة.'),
 ('sedtex', 'Sedimentary textures & structures', 'نسيج الصخور الرسوبية وتراكيبها', 9,
  [], ['T9-01'], ['T9_slide21', 'T9_slide25', 'T9_slide42', 'T9_slide44', 'T9_slide45'], [], [],
  ['Sorting = similarity of grain sizes · Rounding = smoothness of edges · Sphericity = closeness to a sphere', 'Breccia (angular) vs conglomerate (rounded)',
   'Graded bedding: coarse at bottom → fine at top · Cross bedding · Ripple marks · Mud cracks'],
  'كلمة «sorting» وليست sphericity، وهذا خطأ تكرر في أربع نسخ من فاينل 2020.'),
 ('silic', 'Silicate structures & cleavage', 'تراكيب السيليكات والانفصام', 6,
  [], ['T6-02'], ['T6_slide53', 'T6_slide61', 'T6_slide43', 'T6_slide51'], [], [],
  ['SiO₄ tetrahedron: 1 Si + 4 O (Si smaller than O)', 'Olivine single tetrahedra · pyroxene single chain (2 cleavages ~90°) · amphibole double chain (60°/120°) · mica sheets (1 cleavage) · feldspar & quartz 3-D framework'],
  'زوايا الانفصام: pyroxene حوالي 90°، و amphibole حوالي 60° و120°.'),
 ('spread', 'Sea-floor spreading calculation', 'حساب انتشار قاع المحيط', 2,
  [(35, 'area from spreading rate × time')], ['T2-06'], [], [], ['c13'],
  ['area = spreading rate × time (per km of ridge length)'], 'انتبه للوحدات (km/yr × yr).'),
]

def build():
    rows = []
    for x in X:
        k, en, ar, t, ex, fams, lect, lab, crops, labels, trap = x
        srcs = sorted({source_of(p) for p, _ in ex} - {None})
        fin = any(source_of(p) in FINALS for p, _ in ex)
        conc = max((D[f]['nsrc'] for f in fams if f in D), default=0)
        doc = bool(lect or lab)
        score = 4 * len(srcs) + 3 * fin + conc + 2 * doc
        rows.append(dict(x=x, srcs=srcs, fin=fin, conc=conc, doc=doc, score=score))
    rows.sort(key=lambda r: -r['score'])
    for i, r in enumerate(rows, 1):
        r['rank'] = i; r['lvl'] = '🔴' if r['score'] >= 14 else ('🟠' if r['score'] >= 8 else '🟢')
    bp.CSS += '''.g2{display:flex;flex-wrap:wrap;gap:6px}.g2 figure{width:48.5%;margin:0;break-inside:avoid}.g1 figure{margin:0 0 6px;break-inside:avoid}
figure img{max-width:100%;max-height:118mm;display:block;margin:0 auto;border:1px solid #cfd8d6;border-radius:4px}figcaption{font-size:9.3px;color:#45605c;direction:ltr;text-align:left;font-family:Inter}
.lbl li{direction:ltr;text-align:left;font-family:Inter;font-size:10.6px;margin:1px 0}.chip{display:inline-block;border-radius:9px;padding:0 8px;margin:0 0 3px 4px;font-size:10px;background:#eef5f4;color:#0e5a57;font-weight:700}
.chip.no{background:#f3f3f3;color:#888}.ent{break-before:page}'''
    B = ['''<div class="cover"><h1>09 — الرسومات بالأولوية 🎨</h1><div class="sub">كل رسمة ظهرت في أوراق SQU السابقة أو في مواد الدكتورة: المحاضرات والمعامل. مرتبة حسب الأهمية، ومع كل رسمة صورتها الأصلية من الاختبار والمحاضرة، وماذا ترسم وتسمّي، والإجابة.</div>
<div class="note"><b>المصادر وأمانة النقل:</b><br>• صور الاختبارات: قصّ حقيقي من الصفحات الأصلية (gNNN)، والكتابة اليدوية للطلاب.<br>
• صور المحاضرات: شرائح الدكتورة كما هي (رقم الشريحة مكتوب). <b>المتوفر 4 محاضرات فقط:</b> المعادن، النارية، الرسوبية، المتحولة. بقية المواضيع (الصفائح، التراكيب، الزلازل، البراكين، التأريخ، عُمان) لم تُرفع محاضراتها، فرسوماتها من الاختبارات والمعامل فقط.<br>
• صور المعامل: Lab 10 Dating، و Lab 5 Earthquakes من ملف Geology Labs.<br>• الضغط الوحيد ضغط JPEG لتصغير حجم الملف، بلا أي تعديل على المحتوى.</div>
<div class="small">الأولوية = 4 × عدد الاختبارات المختلفة التي سألت عن الرسمة + 3 إذا جاءت في فاينل + تكرار المفهوم (عدد المصادر) + 2 إذا كانت في محاضرة أو معمل الدكتورة. هذا ترتيب مذاكرة مبني على التكرار الفعلي، وليس توقعًا مؤكدًا للأسئلة.</div></div>''']
    B.append('<h2>الترتيب</h2><table><tr><th>#</th><th>الرسمة</th><th>الموضوع</th><th>اختبارات</th><th>فاينل</th><th>محاضرة/معمل</th><th>الأولوية</th></tr>' + ''.join(
        f'<tr><td>{r["rank"]}</td><td>{r["lvl"]} {r["x"][2]} <span class="small en">{e(r["x"][1])}</span></td><td>T{r["x"][3]}</td><td>{len(r["srcs"])}</td><td>{"✓" if r["fin"] else "—"}</td><td>{"✓" if r["doc"] else "—"}</td><td>{r["score"]}</td></tr>' for r in rows) + '</table>')
    B.append('<div class="ok">🔴 = ارسمها بيدك مرتين على الأقل · 🟠 = ارسمها مرة · 🟢 = اقرأها وتعرّف عليها.</div>')
    for r in rows:
        k, en, ar, t, ex, fams, lect, lab, crops, labels, trap = r['x']
        h = [f'<div class="ent"><h2>{r["lvl"]} {r["rank"]}. {ar} <span class="en" style="font-weight:400">· {e(en)}</span></h2>']
        h.append(f'<span class="chip">T{t} {TAR[t]}</span><span class="chip">سُئلت كرسمة في {len(r["srcs"])} اختبار</span>' + ('<span class="chip">ظهرت في فاينل</span>' if r['fin'] else '')
                 + f'<span class="chip">المفهوم تكرر في {r["conc"]} مصادر</span>' + (f'<span class="chip">في مواد الدكتورة</span>' if r['doc'] else '<span class="chip no">لا توجد محاضرة مرفوعة لهذا الموضوع</span>'))
        if ex:
            h.append('<h3>📌 ماذا جاء في الاختبارات</h3><table>' + ''.join(f'<tr><td class="pg" style="width:16%">g{p:03d} · {e(source_of(p))}</td><td class="en">{e(w)}</td></tr>' for p, w in ex) + '</table>')
        else:
            h.append('<h3>📌 في الاختبارات</h3><div class="small">لم تُسأل كرسمة في الأوراق المتوفرة، لكن مفهومها تكرر كأسئلة نصية (انظر الإجابات). الرسمة من محاضرة الدكتورة.</div>')
        h.append('<h3>✏️ ماذا ترسم وتسمّي</h3><ul class="lbl">' + ''.join(f'<li>☐ {e(l)}</li>' for l in labels) + '</ul>')
        h.append('<h3>✅ الإجابات من الأوراق</h3>' + ''.join(
            f'<div class="ans"><b class="en">{e(D[f]["concept"])}</b> <span class="small">({f} · {D[f]["nsrc"]} مصادر · {", ".join("g%03d" % p for p in D[f]["pages"][:6])})</span><br><span class="en">{e(D[f]["answer"])}</span>'
            + (' <span class="tag nv">NEEDS VERIFICATION</span>' if D[f]['verify'] else '') + '</div>' for f in fams if f in D))
        h.append(f'<div class="ans"><b>⚠️ فخ:</b> {e(trap)}</div>')
        if crops:
            h.append('<h3>🖼️ من أوراق الاختبارات (الصورة الأصلية)</h3><div class="g1">' + ''.join(
                f'<figure><img src="{uri(crop_path(c))}"><figcaption>{c} · page g{int(crop_path(c).stem.split("_g")[1]):03d} · {e(source_of(int(crop_path(c).stem.split("_g")[1])))}</figcaption></figure>' for c in crops) + '</div>')
        if lect:
            h.append('<h3>📘 من محاضرة الدكتورة</h3><div class="g2">' + ''.join(
                f'<figure><img src="{uri(LS / (s + ".jpg"))}"><figcaption>{LECT[s.split("_")[0]]} · slide {int(s.split("slide")[1])}</figcaption></figure>' for s in lect) + '</div>')
        if lab:
            h.append('<h3>🧪 من المعمل</h3><div class="g1">' + ''.join(
                f'<figure><img src="{uri(LF / (s + ".jpg"))}"><figcaption>{"Lab 10 — Relative & absolute dating" if s.startswith("lab10") else "Lab 5 — Earthquakes (Geology Labs file, p. 33–34)"} · {e(s.split("_", 1)[1].replace("_", " "))}</figcaption></figure>' for s in lab) + '</div>')
        if k == 'xsec':
            h.append('<div class="small">تمرين المعمل (Part I): في نسخة المعمل المصححة كتب الطالب الترتيب (من الأحدث للأقدم): المقطع 1: D, I, C, B, A, J, F, E, G, K, H، والمقطع 2: L, D, J, K, I, H, A, B, C, E, F, G. <span class="tag nv">NEEDS VERIFICATION</span> لأنها إجابة طالب وليست مفتاحًا رسميًا.</div>')
        B.append(''.join(h) + '</div>')
    B.append('<h2 class="pb">✍️ اختبر نفسك: ارسم من الذاكرة</h2><div class="small">على ورقة بيضاء، بدون النظر للملف. ثم قارن.</div><table><tr><th>✔</th><th>الرسمة</th><th>يجب أن تحتوي على</th></tr>' + ''.join(
        f'<tr><td>☐</td><td>{r["lvl"]} {r["x"][2]}</td><td class="en small">{e(" · ".join(l.split(":")[0] for l in r["x"][9][:4]))}</td></tr>' for r in rows) + '</table>')
    bp.render('09_DIAGRAMS_BY_PRIORITY', ''.join(B), 'Diagrams by Priority')
    return rows

if __name__ == '__main__':
    for r in build(): print(r['rank'], r['score'], r['x'][0], len(r['srcs']), r['fin'], r['conc'], r['doc'])
