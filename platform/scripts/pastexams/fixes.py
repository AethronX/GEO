# Corrections after visual re-check of every cited page (P11 photos re-read; OCR pages matched by text).
from bank_a import FAM, F
import bank_b  # noqa
D = {f['id']: f for f in FAM}
def rm(fid, *pages):
    D[fid]['variants'] = [v for v in D[fid]['variants'] if v[0] not in pages]
def mv(fid, old, new):
    D[fid]['variants'] = [(new if p == old else p, t) for p, t in D[fid]['variants']]
def add(fid, *vs):
    D[fid]['variants'] += list(vs)
def setf(fid, **kw):
    D[fid].update(kw)

rm('T1-01', 245); add('T1-01', (245, 'Short: Earthquake waves provide information about the internal structure ... (answer sheet, copy of Test 2)'))
rm('T2-19', 192); mv('T5-07', 158, 159)
rm('T2-03', 225); mv('T3-03', 222, 219); mv('T3-08', 214, 216); mv('T5-06', 222, 219)
add('T2-02', (28, 'At divergent or spreading centres — Select one or more: a. new rhyolitic ocean is created ... (online)'))
setf('T2-06', answer='d) 62 km² (9.4 km/yr × 6.6 yr = 62.04 → per km of ridge length)', verify=True)
rm('T6-01', 12, 174); add('T6-01', (148, 'The chemical formula of calcite: CaCO3 (typed collection MCQ)'), (175, 'Calcite formula (quiz, copy)'))
mv('T6-01', 231, 237)
D['T6-01']['variants'] = [(p, ('The mineral that reacts readily with hydrochloric acid producing visible bubbles of carbon dioxide gas is ___ → calcite' if p in (162, 189) else t)) for p, t in D['T6-01']['variants']]
rm('T6-02', 148, 20); add('T6-02', (149, 'The most abundant elements in Earth\'s crust are ... → O and Si'), (62, 'Which of the following minerals is not a silicate? A. quartz B. muscovite C. feldspar D. (calcite/halite)'))
rm('T6-03', 149); add('T6-03', (157, 'Cleavage ... (typed T/F)'), (188, 'Cleavage ... (T/F)'))
rm('T6-04', 148, 149); add('T6-04', (62, 'In which type of chemical bonding are electrons shared between adjacent atoms? A. ionic B. subatomic C. covalent D. isotopic → C'), (150, 'atomic number (typed collection)'))
rm('T6-05', 148, 19, 211); add('T6-05', (53, 'Rocks consist of smaller crystals or grains called minerals. (T/F) → T'), (158, 'Mineral definition (typed T/F)'), (201, '(same T/F block, MID-D)'))
rm('T6-06', 17, 211); mv('T6-06', 237, 238)
mv('T7-01', 230, 232)
D['T7-01']['variants'] = [(p, ('Which one shows the correct order (left to right) of decreasing magma viscosity? a. Rhyolite, andesite, basalt b. Andesite, rhyolite, basalt c. Basalt, rhyolite, andesite d. Basalt, andesite, rhyolite → a' if p == 232 else t)) for p, t in D['T7-01']['variants']]
rm('T7-03', 21, 12, 174); mv('T7-03', 211, 213); add('T7-03', (14, 'Pyroxene is abundant in ___ a. Andesite b. Granite c. Diorite d. Basalt → d'), (54, '(same, online)'))
mv('T7-04', 211, 213); add('T7-04', (54, 'Porphyritic texture composed of two distinctly different crystal sizes. (T/F) → T'))
D['T7-05']['variants'] = [v for v in D['T7-05']['variants'] if v[0] != 211] + [
    (210, 'Cooling of intermediate composition lava produces andesite. (T/F) → T'), (50, '(same, online)'),
    (213, 'Which pairs of intrusive and extrusive rocks have the same chemical composition? a. granite & andesite b. gabbro & basalt c. diorite & basalt d. gabbro & granite → b'),
    (48, 'Pairs with same composition — Select one or more: a. granite and rhyolite b. gabbro and basalt c. diorite and basalt ... → a, b'), (53, '(same, online)'),
    (62, 'Which igneous rocks exhibit phaneritic texture? → granite, gabbro')]
mv('T7-05', 55, 214); add('T7-05', (55, 'Aphanitic texture ... (online, copy)'))
rm('T7-06', 148); add('T7-06', (159, 'Last minerals to crystallize ... quartz (typed T/F)'))
rm('T7-07', 13, 196, 211); mv('T7-07', 234, 236); add('T7-07', (210, 'A ___ is the second largest body of intrusive igneous rock. a. Dike b. Batholith c. Laccolith d. Sill'), (50, '(same, online)'),
   (14, 'All the followings are intrusive structures except for — Select one or more: a. dyke b. pillow lava c. columnar basalt ...'))
setf('T7-07', answer='Second-largest (exam options): Laccolith (batholith = largest) ; dike = discordant tabular ; sill = concordant ; pillow lava & columnar basalt are NOT intrusive', verify=True)
mv('T8-01', 229, 231); mv('T8-01', 232, 234); add('T8-01', (17, 'What is the main composition in a shield type volcano? a. Intermediate b. Carbonates ... → basaltic'))
D['T8-01']['variants'] = [(p, ('Shield volcanoes are pouring lava that has a. high viscosity b. low silica content c. high gas content d. low temperature → b' if p == 231 else t)) for p, t in D['T8-01']['variants']]
rm('T8-03', 64, 17); add('T8-03', (62, 'caldera (Test 1 2009)'), (154, 'caldera (typed collection)'))
rm('T9-02', 196); add('T9-02', (6, 'Complete the table: grain size / sediment name / rock name'))
D['T9-03']['variants'] = [v for v in D['T9-03']['variants'] if v[0] not in (57, 214, 211)] + [
    (215, 'The chemical sedimentary rock that contains loose shell fragments seen by unaided eye is called ___ → coquina'), (57, '(same, online)'),
    (212, 'The rock that is formed from the silica precipitates from solution is called ___ → chert'),
    (24, 'All of the followings are biochemical sedimentary rocks except for — a. Chalk b. Coquina c. Dolomite d. Travertine')]
D['T9-04']['variants'] = [
    (43, 'Which of the following depositional environments will create evaporites? Select one or more: a. aeolian dunes b. lakes c. dry lakes d. ocean beds e. sabkha'),
    (97, '(same, Final 2020) a. Lakes b. Ocean beds c. Aeolian dunes d. Dry lakes e. sabkha'), (99, '(same, other student)'),
    (9, 'Q8 matching: Eolian → siliciclastic environment')]
setf('T9-04', answer='sabkha + dry lakes (playa) — saline lakes possibly also; NOT aeolian dunes', verify=True)
D['T9-05']['variants'] = [(196, 'Complete the rock cycle: 1 Weathering 2 ___ 3 ___ 4 Lithification'), (149, 'compaction and cementation (typed collection)'),
    (213, 'Wind action can transport mainly ___ size grains a. Silt b. Pebble c. Boulder d. Cobble → a')]
D['T10-01']['variants'] = [v for v in D['T10-01']['variants'] if v[0] != 221] + [
    (219, 'Select the correct order from low grade to high grade metamorphism: a. Slate-Gneiss-Schist b. Slate-Schist-Gneiss c. Gneiss-Schist-Slate d. Slate-Gneiss-Phyllite → b'),
    (219, 'The very fine-grained sedimentary rocks of shale, mudstone and siltstone can be considered the parent rocks of? a. Schist b. Slate c. Marble d. Quartzite → b'), (224, '(same, Spring21)')]
D['T10-02']['variants'] = [v for v in D['T10-02']['variants'] if v[0] not in (13, 169, 222)] + [
    (224, 'Shallow crustal rocks are metamorphosed because of? a. heat from deeply buried strata b. subducting earth block c. pressure from subsiding block d. heat from the rising magma → d'),
    (222, 'Because contact metamorphism involves differential stress, the resulting metamorphic rocks are foliated. (T/F) → F'),
    (149, 'metamorphic aureole (typed collection)'), (175, 'metamorphic aureole (quiz)')]
D['T10-05']['variants'] = [
    (223, 'The agents of metamorphism include heat, pressure, differential stress and chemically active fluids. During metamorphism, rocks may be subjected to only three metamorphic agents simultaneously. (T/F) → F'),
    (221, 'Metamorphism is the process where a. the rock might melt b. the rock change minerals and texture but not chemical composition c. the rock change minerals and texture and possibly chemical composition d. None → c'), (226, '(same)'),
    (217, 'Temperature plays a key role during metamorphism. When metamorphic rocks are heated, they eventually reach a temperature at which one or more minerals become chemically ___ a. Neutralized b. All c. Stable d. Unstable → d'),
    (216, 'The mineral content in metamorphic rocks is ideally a change from a. high→medium b. high→low c. low grade to high grade d. medium→hydrothermal → c'),
    (30, 'During metamorphism the rock must remain essentially solid. (T/F) → T'),
    (149, 'regional metamorphism (typed collection)'), (175, 'regional metamorphism (quiz)'), (185, 'Define: Regional metamorphism (2 points)')]
setf('T10-05', answer='g223 FALSE (all four agents can act together) ; g221/g226 c) minerals + texture + possibly chemical ; g217 unstable ; g216 low→high grade ; g030 TRUE (stays solid)', verify=False)
D['T12-03']['variants'] = [v for v in D['T12-03']['variants'] if v[0] not in (221, 212)] + [
    (222, 'The principle of Faunal Succession suggests that: a. None b. The succession of fossils determines the order and time of deposition c. The age of trilobites is a good indicator of age of index fossils d. not possible → b'), (224, '(same)'),
    (223, 'Included fragments in rocks are always older than the rock in which they occur. (T/F) → T')]
D['T12-06']['variants'] = [
    (221, 'The rocks beneath a disconformity can be — Select one or more: a. flat lying cherts b. dipping conglomerates c. metamorphic or igneous rocks d. dipping sandstones e. flat lying sandstones'),
    (218, '(same, reordered)'), (227, '(same)'), (121, '(same, Final 2020)'), (122, '(same, other student)'), (142, '(same)'),
    (198, 'Draw: Angular unconformity ; Nonconformity'), (9, '7.d What type of unconformity is represented by surface M?'),
    (11, '10.B) There is a major unconformity within Supersequence ___ and the type of the unconformity is ___')]
setf('T12-06', answer='a) flat lying cherts + e) flat lying sandstones (sedimentary, parallel to beds above)')
D['T12-07']['variants'] = [v for v in D['T12-07']['variants'] if v[0] not in (221, 30)] + [
    (218, 'Index fossils are — Select one or more: a. distinctive or easily recognizable b. abundant c. very rare d. widespread geographically e. limited to a short span of geologic time → a, b, d, e'),
    (157, 'index fossil (typed T/F)'), (159, 'index fossil (typed)'), (177, 'index fossil (quiz)')]
F('T12-09', 12, 'MCQ', 'd) they provide information about the age and characteristics of sedimentary rocks',
  'المؤشرات البيئية (environmental indicators) في المضاهاة: الأحافير تعطي معلومات عن العمر وعن بيئة الترسيب وخصائص الصخور الرسوبية.',
  [(220, 'Environmental Indicators are important in fossil correlation because: a. they provide knowledge about the type of rocks b. they provide information about the age and characteristics of sedimentary rocks c. knowledge about animal kingdom d. important indicators in sequence stratigraphy'),
   (225, '(same, reordered)'), (226, '(same)')], ver=True, c='Fossils as environmental indicators')
rm('T13-04', 15, 212); add('T13-04', (40, 'In absolute dating we use reversed osmosis to estimate the half life of an isotope. (T/F) → F'), (257, '(same, copy)'))
add('T13-01', (13, 'A rock was dated using Carbon-14 (half life = 5730 years). Percentage of parent atoms 12.5% → age? → 3 × 5730 = 17,190 years'))
rm('T13-03', 179); add('T13-03', (180, 'beta / atomic number (quiz)'), (250, 'atomic number (Yes/No quiz)'))
D['T14-01']['variants'] = [(11, D['T14-01']['variants'][0][1]), (252, '(copy of the same final page)'), (76, D['T14-01']['variants'][1][1])]
D['T14-02']['variants'] = [(95, D['T14-02']['variants'][0][1]), (124, '(same, other student)'),
    (47, 'One of the Oman\'s stratigraphic unit is the ___ Formation that represents the ancient deep sediments obducted on the ancient continental platform')]
D['T14-06']['variants'] = [(105, 'The chromites in Oman are found in supersequence B & not C. (T/F)'), (129, '(same)'), (147, '(same, typed collection)')]
setf('T14-06', type='T/F', answer='TRUE — chromite is in the Semail ophiolite peridotites = supersequence B', verify=False)
D['T14-07']['variants'] = [(109, 'In consideration of the Tertiary rocks in Oman: a. Oman was covered by sea b. Oman was land with dry conditions c. Oman was land with tropical climatic conditions d. Oman was land'),
    (144, '(same, reordered)'), (49, 'Similar to the Tertiary sediments in Oman, the ___ (use two words) rocks are also formed in the continental shelf as shallow marine sediments')]
setf('T14-07', answer='a) Oman was covered by sea (shallow-marine limestones) ; g049 two words → likely "Hajar Supergroup" (carbonate shelf) — NEEDS VERIFICATION')
D['T14-08']['variants'] = [(136, 'The core of the Jabal Akhdar represents the super-sequence ___'), (258, '(same)')]
setf('T14-08', type='Fill', answer='A (supersequence A — autochthonous shelf/basement exposed in the dome)')
add('T14-03', (36, 'Oman\'s geology is unique because of the complete sequence of ophiolites. (T/F) → T'),
    (245, 'What is meant by Samail Ophiolite? (3 points) (answer sheet)'))
F('T14-09', 14, 'Fill', 'Tethys (Neo-Tethys) Ocean',
  'محيط التيثس (Neo-Tethys) انفتح بين الصفيحة العربية وأوراسيا، وإغلاقه أدى إلى إزاحة الأفيوليت وتكوين جبال الحجر.',
  [(19, 'The ancient sea that was open around 120 million years ago and its closure resulted in the formation of the spectacular Oman\'s geology is called ___')], ver=True, c='Tethys Ocean')
rm('T1-01', 245); rm('T6-05', 158)
add('T3-06', (245, 'Earthquake waves provide information about the internal structure and composition of the Earth (answer sheet to "two advantages of earthquakes")'))
rm('T12-01', 252); rm('T13-03', 252); rm('T3-07', 201, 247); rm('T10-02', 47)
mv('T7-01', 149, 150)
add('T10-02', (162, 'Hornfels ... (fill, Arabic-UI exam)'))
# --- additions from the visual check of g006-g011, g164-g165, g180 (graded pages: official ticks/crosses) ---
add('T7-04', (6, '23. Porphyritic textures in igneous rocks result from crystallization of magmas due to a. low silica b. high dissolved gasses c. a two-stage process, first slow and then rapid cooling d. a two-stage process, first rapid and then slow cooling → c'))
add('T8-01', (6, '24. Kilauea is one of the world\'s most famous a. shield volcano b. cinder cone c. flood basalt d. stratovolcano → a (student chose d: marked ✗)'))
add('T10-05', (6, '25. One of the following is not an agent of metamorphism: a. migrating solutions b. erosion c. heat d. pressure → b'))
add('T13-01', (6, '26. If a radioactive isotope has a half-life of 10,000 years and 12.5% of it remains, the mineral is? a. 10,000 b. 20,000 c. 30,000 d. 40,000 years → c'))
add('T7-02', (6, 'Q4.A) Complete the table with the magma types and the MOST COMMON igneous rocks they produce (9 points): silica 45–55% / 55–65% / >65% → magma type, volcanic rock, plutonic rock'))
D['T9-02']['variants'] = [(6, '4 B) Complete the table: sediment grain size (mm) 2–256 / 1/16–2 / 0.004–0.062 / <1/256 → sediment name & common clastic rock (8 points)')] + [v for v in D['T9-02']['variants'] if v[0] != 6]
setf('T9-02', answer='2–256 mm gravel → conglomerate (rounded) / breccia (angular) ; 1/16–2 sand → sandstone ; 0.004–0.062 silt → siltstone ; <1/256 clay → shale ; exam MCQ: rounded > 4 mm → conglomerate')
add('T3-08', (164, 'Referring to the diagram above, path B is: a. deposition, lithification and crystallization b. uplift, weathering and erosion, deposition c. deposition, heat & pressure, weathering d. melting, crystallization, heat & pressure → b (official ✓)'),
    (165, 'Referring to the diagram above, path A is: a. cooling and uplift b. weathering and deposition c. burial and lithification d. cooling and crystallization → c (official ✓)'))
setf('T3-08', answer='Path B (igneous → sediments) = uplift, weathering & erosion, deposition ; Path A (sediments → sedimentary) = burial & lithification ; metamorphic → melt → igneous = cooling/crystallization')
add('T4-02', (165, 'In the following illustration (normal-fault block with trees), what block is the White Pine located on? a. Miner\'s hanging wall b. Miner\'s fault plane c. Footwall d. Miner\'s fault scarp → c (official ✓)'))
add('T5-04', (165, 'While magnitude of an earthquake can describe the size of an earthquake, the intensity of an earthquake will vary depending on where you are. (T/F) → T (official ✓)'))
add('T3-05', (165, 'Density and temperature increase from: a. outer core to inner core b. upper to lower mantle c. crust to inner core d. all of above e. none → d (official ✓)'))
add('T3-04', (164, 'The ___ is the thinnest layer of the Earth: a. Mesosphere b. Crust c. Asthenosphere d. Outer core e. Inner core → b (official ✓)'))
add('T2-03', (164, 'Pull-apart rift zones are generally associated with ___ plate boundary: a. Convergent b. Divergent c. Destructive d. Transform → b (official ✓)'))
setf('T2-03', answer='Divergent (official answer shown ✓ on g164)', verify=False)
add('T3-04', (180, 'Complete: The deepest point in ocean is ___ km (Mariana trench) ; highest point on land ___ km (Everest) ; average continental elevation ___'))
add('T3-03', (180, 'The discontinuity between the crust and mantle is known as ___ → Moho'))
add('T4-12', (180, 'E- Draw the following on the other side of the page: 1-Normal Fault 2-Reverse Fault 3-Dextral Fault 4-Graben Structure 5-Anticline 6-Overfold'))
add('T12-03', (180, 'D- List 4 of the basic principles in geology → original horizontality, superposition, cross-cutting relationships, inclusions'),
    (180, 'Tongue stones were believed to have been put in rocks by devils, however, Steno was able to illustrate that these were actually: a. fossil shark teeth ... → a'))
add('T12-06', (180, 'One of the following involves tilting of strata: a. Angular unconformity b. Paraconformity c. Disconformity d. Nonconformity → a'))
F('T6-07', 6, 'Sketch', 'Corundum (9) > Quartz (7) > Fluorite (4) > Calcite (3) > Gypsum (2) > Talc (1) ; fingernail (≈2.5) scratches talc and gypsum',
  'مقياس موس: 1 talc، 2 gypsum، 3 calcite، 4 fluorite، 5 apatite، 6 orthoclase، 7 quartz، 8 topaz، 9 corundum، 10 diamond. الظفر ≈2.5، العملة النحاسية ≈3.5، الزجاج ≈5.5. الطالب وضع gypsum بعد quartz وأخذ 3 من 6.',
  [(7, '4.C) Arrange the following minerals according to their hardness (6 Points): Quartz, Flourite, Corundum, Calcite, Talc, and Gypsum — Hardest → Softest. Which of these minerals can be easily scratched with fingernail, why?'),
   (162, 'A measure of the resistance of a mineral to abrasion or scratching is ___ → hardness'), (189, '(same, Test 1 2009)')],
  trap='اكتب الأقسى أولًا كما يطلب السؤال (Hardest → Softest).', img=True, c='Mohs hardness order')
F('T5-12', 5, 'Diagram', 'Label: lithosphere (rigid, top ~100 km) → asthenosphere (low-velocity zone) → mantle → outer core (~2900 km: S-waves vanish, P drops) → inner core (~5150 km: P speeds up)',
  'رسم سرعات P و S مع العمق: عند ~2900 km تختفي موجات S (لب خارجي سائل) وتنخفض سرعة P فجأة. عند ~5150 km تزيد سرعة P (لب داخلي صلب). المنطقة قليلة السرعة قرب 100–250 km = asthenosphere.',
  [(8, 'Q6. Complete the diagram below by filling in the blanks. This is a graph of P and S wave velocities against depth in the Earth (7 Points)')],
  img=True, c='P/S velocity–depth graph')

# --- Diagram questions found in the diagrams pass (31 Dec): previously missing from the bank ---
add('T3-08', (172, 'Referring to the diagram what factor(s) are responsible for path C (sedimentary → metamorphic)? a. heat and pressure b. melting c. burial and lithification d. crystallization → a (official ✓)'))
F('T4-14', 4, 'Diagram', 'b) right-lateral strike-slip fault (official ✓)',
  'صف البامبو انقطع وانزاح أفقيًا ← الحركة أفقية موازية لاتجاه الصدع = strike-slip. قف على كتلة وانظر للكتلة المقابلة: إذا تحركت لليمين فهو right-lateral (dextral).',
  [(170, 'In the following block diagram (row of bamboo offset), what kind of fault is illustrated? a. left-lateral strike-slip fault b. right-lateral strike-slip fault c. strike-dip fault d. slip-dip fault → b (official ✓)')],
  trap='لا يهم من أي جهة تنظر: الكتلة المقابلة تتحرك لنفس الجهة دائمًا.', img=True, c='Strike-slip fault from offset feature')
F('T12-10', 12, 'Diagram', 'NEEDS VERIFICATION: c is false (Dike A and Fault A do not meet). a and b cannot be decided by cross-cutting because Dike A touches neither the sill nor Fault B. d depends on whether Dike A stops beneath the shale (if it does, d is true).',
  'قاعدة cross-cutting تعمل فقط بين جسمين يتقاطعان فعلًا. ابحث أولًا: هل يلمس الجسمان بعضهما؟ إن لم يلمسا فلا يمكن الحكم بالقطع.',
  [(26, 'The following statements are correct based on the diagram below (block diagram: conglomerate, shale, sandstone, sill, batholith, Dike A, Dike B, Fault A, Fault B). Select one or more: a. Dike A is younger than the sill b. Dike A is younger than Fault B c. Dike A cross cuts fault A d. Shale is younger than Dike A'),
   (256, '(same, online copy, rotated photo)')],
  trap='«Select one or more»: لا تختر عبارة لا يثبتها الرسم.', ver=True, img=True, c='Block-diagram cross-cutting statements')
F('T12-11', 12, 'Diagram', 'NEEDS VERIFICATION: the photo of the cross-section is cut off. The student wrote B (oldest) and C (youngest); this cannot be checked from the page.',
  'الأقدم: أسفل طبقة لم يقطعها شيء. الأحدث: الجسم الذي يقطع كل شيء (dike أو fault) أو الطبقة فوق سطح التعرية.',
  [(197, '19. Using the cross-section, the oldest rock unit is ___ and the youngest rock unit is ___ (units A–D; figure cut off in the photo)')],
  ver=True, img=True, c='Cross-section oldest / youngest unit')
F('T5-13', 5, 'Calc', 'S−P = 08:05.2 − 07:58.2 = 7 min ; Δ = 7 ÷ (1/300 − 1/500) = 5250 km ; t0 = tp − Δ/Vp = 07:58.2 − 10.5 min = 07 h 47.7 min',
  'من سجل الزلزال: الفرق بين وصول S و P يحدد المسافة: d = (ts − tp) ÷ (1/Vs − 1/Vp). وقت الحدوث: t0 = tp − d/Vp. نفس الطريقة في Lab 5 (Earthquakes).',
  [(200, 'QUESTION 7 (5 Points): P-wave arrival 07 Hrs 58.2 Min, S-wave arrival 08 Hrs 05.2 Min. Calculate (i) S-P time difference (ii) epicentral distance (Δ) and (iii) origin time (t0). Use Vp = 500 km/min and Vs = 300 km/min.'),
   (200, 'QUESTION 6 (4 Points): Draw a figure with labels showing different earthquake parameters as discussed in the class: focus, epicentre, epicentral distance, focal depth')],
  trap='وقت الحدوث = ساعة كاملة (07 h 47.7 min) وليس 7.7 min. الطالب كتب 7.7 min فأُعطي ✗.', img=True, c='S–P epicentral distance & origin time')
