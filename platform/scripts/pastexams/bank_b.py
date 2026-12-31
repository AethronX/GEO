# Curated families of ORIGINAL past-exam questions (topics 6-14). Same format as bank_a.
from bank_a import F, FAM

# ---------------- T6 Minerals ----------------
F('T6-01',6,'MCQ','c) CaCO3',
  'Calcite = CaCO3 (كربونات الكالسيوم)، يفور مع HCl المخفف. Dolomite = CaMg(CO3)2. Gypsum = CaSO4·2H2O. Halite = NaCl.',
  [(12,'The chemical formula of calcite is a) CaSO4 b) CaMg(CO3)2 c) CaCO3 d) NaCl'),(174,'(same quiz, copy)'),
   (162,'___ is a mineral that fizzes (effervesces) in dilute HCl. → calcite'),(189,'Calcite fizzes in dilute HCl → (fill)'),
   (231,'Calcium sulfate mineral with water is called gypsum. (T/F) → T'),
   (131,'Which minerals contain magnesium (Mg)? Select one or more: Galena, Olivine, Calcite, Dolomite, Magnetite → Olivine, Dolomite')],
  trap='كربونات (CO3) ≠ كبريتات (SO4). والـ dolomite فيه Mg.', d=1, c='Mineral formulas')
F('T6-02',6,'MCQ','b) smaller than oxygen ; SiO4 tetrahedron = 1 Si + 4 O',
  'وحدة السيليكات الأساسية = رباعي الأوجه SiO4: ذرة سيليكون صغيرة في الوسط و4 أكسجين كبيرة حولها. O و Si أكثر عنصرين في القشرة.',
  [(12,'The silicon atom is a) larger than oxygen b) smaller than oxygen c) same size d) ...'),(174,'(copy)'),
   (148,'The most abundant elements in Earth\'s crust are a) O and Si b) Fe and Mg ... → a'),
   (20,'A silica tetrahedron consists of ... (online quiz)'),
   (187,'Halite is a silicate mineral. → F (halide)'),
   (5,'20. Which one of the following is NOT a silicate mineral? a. Feldspar b. Gypsum c. Quartz d. Olivine → b')],
  trap='"NOT a silicate": اختر الكبريتات/الكربونات/الهاليدات.', d=1, c='Silicate structure')
F('T6-03',6,'MCQ','cleavage = tendency to break along planes of weak bonding ; hardness = resistance to scratching (Mohs)',
  'Cleavage: انكسار على مستويات ضعيفة ملساء. Fracture: انكسار غير منتظم (quartz = conchoidal). Hardness: مقاومة الخدش (Mohs 1 talc … 10 diamond). Streak: لون المسحوق. Luster: لمعان.',
  [(12,'Cleavage is the tendency of a mineral to a) break along planes of weak bonding ...'),(174,'(copy)'),
   (162,'The resistance of a mineral to scratching is called ___ → hardness'),(189,'(same) → hardness'),
   (189,'Matching (6 pts): diamond → hardest; gold → high specific gravity / metallic luster; ...'),
   (19,'Streak is ... (online)'),(149,'Which property is the most reliable for identifying a mineral? (MCQ)')],
  trap='color أقل الخواص موثوقية، والـ streak أوثق منه.', d=1, c='Physical properties')
F('T6-04',6,'Fill','covalent (shares electrons) ; ionic (transfers electrons)',
  'Ionic bond: انتقال إلكترونات (NaCl). Covalent bond: مشاركة إلكترونات (diamond, quartz). Metallic: إلكترونات حرة (gold).',
  [(187,'In covalent bonding atoms share electrons. → T'),(148,'Atoms that share electrons form a(n) ___ bond. → covalent'),
   (190,'An atom with atomic number 20 has ___ protons. → 20 (Ca)'),(149,'(same, typed collection)')], d=1, c='Chemical bonds / atoms')
F('T6-05',6,'T/F','TRUE ; a mineral is naturally occurring, inorganic, solid, definite chemical composition, ordered crystalline structure',
  'تعريف المعدن 5 شروط. الصخر = تجمّع معادن. الزجاج البركاني (obsidian) ليس معدنًا لأنه بلا بنية بلورية.',
  [(211,'Rocks consist of minerals. (T/F) → T'),(212,'(same, Spring21)'),
   (148,'A mineral must be: a) naturally occurring b) inorganic c) solid with crystalline structure d) all → d'),
   (19,'Which is NOT a mineral? (online)'),(182,'Quartz is not a metamorphic rock / quartz is a mineral (MCQ: which is not a metamorphic rock? → quartz)')],
  d=1, c='Mineral definition')
F('T6-06',6,'T/F','g233 TRUE (biotite & hornblende are ferromagnesian) ; g237 TRUE (quartz, muscovite, orthoclase are felsic)',
  'المعادن الداكنة (ferromagnesian, mafic) غنية بـ Fe و Mg: olivine, pyroxene (augite), amphibole (hornblende), biotite. المعادن الفاتحة (felsic): quartz, K-feldspar (orthoclase), muscovite, Na-plagioclase.',
  [(233,'Biotite and hornblende minerals are ferromagnesian. (T/F)'),(237,'Common felsic minerals are quartz, muscovite and orthoclase. (T/F)'),
   (235,'Dark coloured minerals contain more Fe than Si. (T/F)'),
   (211,'(Q8) ... quartz (light silicate) — online'),(17,'Which is a ferromagnesian silicate? (online)')],
  trap='g235 تحتاج تأكيد: الداكنة فيها Fe/Mg أكثر من الفاتحة، لكن Si يبقى أكثر من Fe فيها.', ver=True, c='Light vs dark silicates')

# ---------------- T7 Igneous rocks ----------------
F('T7-01',7,'MCQ','Silica (increasing silica INCREASES viscosity)',
  'اللزوجة تزيد بزيادة السيليكا وتقل بزيادة الحرارة والغازات/الماء. فالسيليكا هي الوحيدة التي لا تخفض اللزوجة.',
  [(51,'Which of the following is not decreasing the magma viscosity: a. Gas b. Silica c. Water d. Temperature'),(41,'(same, online)'),(211,'(same, Spring21)'),
   (190,'Viscosity of magma depends on all of the following EXCEPT a) temperature b) silica c) dissolved gases d) age of parent material → d'),(149,'(same, typed)'),
   (230,'Decreasing order of viscosity: rhyolite – andesite – basalt. (T/F) → T'),
   (187,'Explosive eruptions are associated with high-silica magma. → T')],
  trap='صيغة "NOT decreasing" و"EXCEPT".', d=1, c='Magma viscosity')
F('T7-02',7,'MCQ','Granite (felsic: highest quartz) ; basalt/gabbro lowest',
  'كمية الكوارتز والسيليكا تزيد هكذا: ultramafic (peridotite) < mafic (basalt/gabbro) < intermediate (andesite/diorite) < felsic (rhyolite/granite).',
  [(52,'Which of the following rocks has the highest content of quartz? a. Basalt b. Granite c. Andesite d. Peridotite'),(102,'(same, Final 2020)'),(211,'(same)'),
   (56,'Three rocks A, B, C crystallized at 1200, 900 and 750 °C; correct order of silica content from low to high → A-B-C'),(214,'(same)'),
   (58,'Obsidian glass is generally ___ in composition → felsic'),(215,'(same)')], d=1, c='Composition series')
F('T7-03',7,'MCQ','Pyroxene (augite) + Ca-plagioclase in basalt/gabbro ; gabbro = Ca-plagioclase + augite (+ olivine)',
  'البازلت والجابرو (mafic): Ca-plagioclase + pyroxene (augite) ± olivine. الجرانيت والريوليت (felsic): quartz + K-feldspar + Na-plagioclase + muscovite/biotite.',
  [(211,'Q15: Which mineral is common in basalt? → pyroxene'),(213,'(same)'),(21,'(same, online)'),
   (12,'Gabbro is composed mainly of ... (quiz)'),(174,'(copy)'),
   (58,'Gabbro contains: a) quartz, orthoclase b) muscovite ... d) Ca-plagioclase, augite, biotite and hornblende → (d per exam)'),(215,'(same)')],
  ver=True, c='Mineral content of igneous rocks')
F('T7-04',7,'T/F','TRUE — porphyritic = two crystal sizes (phenocrysts in fine groundmass) = two-stage cooling',
  'Porphyritic: بلورات كبيرة (phenocrysts) داخل أرضية ناعمة (groundmass). تبرد الصهارة ببطء في العمق ثم بسرعة قرب السطح.',
  [(211,'Porphyritic texture has two distinct crystal sizes. (T/F) → T'),(229,'(same, SUM20 Quiz 2)'),
   (90,'Which processes create an igneous rock with porphyritic texture? → crystallized partly at depth, then magma moved to a shallower level'),
   (187,'Porphyritic texture indicates two stages of cooling. → T'),
   (12,'Porphyritic texture = large crystals in a fine-grained matrix (quiz)'),(174,'(copy)'),
   (162,'The fine-grained matrix of a porphyritic rock is called ___ → groundmass'),(189,'(same)')], d=1, c='Porphyritic texture')
F('T7-05',7,'T/F','TRUE (aphanitic = crystals too small to see) ; phaneritic = visible (granite, gabbro)',
  'Aphanitic: ناعم الحبيبات (تبريد سريع، بركاني). Phaneritic: خشن الحبيبات (تبريد بطيء، جوفي). Glassy: بلا بلورات (obsidian). Vesicular: فقاعات (pumice, scoria).',
  [(55,'Aphanitic texture: crystals are too small to be seen without a microscope. (T/F)'),
   (187,'Granite and gabbro have phaneritic texture. → T'),
   (230,'Intermediate aphanitic rock is diorite. (T/F) → F (andesite; diorite is phaneritic)'),
   (211,'Cooling of intermediate lava produces andesite. (T/F) → T'),
   (162,'Basalt is the fine-grained equivalent of ___ → gabbro'),(189,'(same) → gabbro'),
   (211,'Granite – rhyolite and gabbro – basalt are pairs of the same composition. → T')],
  trap='diorite (خشن) ↔ andesite (ناعم): نفس التركيب، ونسيج مختلف.', d=1, c='Igneous textures & pairs')
F('T7-06',7,'MCQ','Ca-plagioclase (first in continuous series) ; olivine first in discontinuous ; quartz last',
  'Bowen\'s reaction series: أول ما يتبلور (أعلى حرارة): olivine (السلسلة المتقطعة) و Ca-plagioclase (السلسلة المستمرة). آخر ما يتبلور: K-feldspar، muscovite، quartz. Na-plagioclase يتبلور في حرارة منخفضة.',
  [(228,'According to Bowen Series, the mineral solidified first of the continuous series is: → Ca-plagioclase (official reviewed answer shown)'),
   (77,'According to Bowen, minerals that crystallize first form at higher temperature. (T/F) → T'),(106,'(same)'),(107,'(same)'),
   (58,'Na-plagioclase forms at low temperature contrary to Ca-plagioclase. (T/F) → T'),(215,'(same)'),
   (148,'The last mineral to crystallize from magma is a) olivine b) quartz ... → quartz')],
  d=2, c='Bowen\'s reaction series')
F('T7-07',7,'MCQ','Batholith (largest) ; second-largest = stock/laccolith ; dike = discordant tabular ; sill = concordant tabular',
  'الأجسام الجوفية (plutons): batholith > 100 km² (الأكبر)، stock < 100 km². Dike: لوحي يقطع الطبقات (discordant). Sill: لوحي موازٍ للطبقات (concordant). Laccolith: قبّة موازية للطبقات.',
  [(211,'Q1: The second largest intrusive body is ___ (Spring21) — options include batholith/stock/laccolith'),(13,'(same, online)'),
   (234,'A tabular intrusion oblique (cutting across) the layers is named dike. (T/F) → T'),
   (58,'A volcanic neck is created after volcanic activity and erosion. → T'),(215,'(same)'),
   (196,'Which of these indicates the crust is being compressed? (dykes and sills = options)')],
  ver=True, c='Intrusive bodies')

# ---------------- T8 Volcanoes ----------------
F('T8-01',8,'MCQ','d) A shield volcano, produced by a non-viscous (basaltic) magma',
  'Shield volcano: منحدرات لطيفة، لابة بازلتية سائلة منخفضة السيليكا (Hawaii, Mauna Loa). Composite/strato: مخروط حاد، طبقات لابة ورماد، صهارة andesitic لزجة، ثورات متكررة. Cinder cone: صغير حاد من فتات pyroclastic.',
  [(5,'21. On the island of Mauna Loa, in Hawaii, you see a volcano with a topographic profile that looks like the following sketch: What kind of volcano would this be, and what kind of magma it produced? a. strato, viscous b. strato, non-viscous c. shield, viscous d. shield, non-viscous'),
   (56,'Shield volcano main composition → basaltic'),(214,'(same)'),
   (229,'Shield volcano lava has low silica content. (T/F) → T'),
   (187,'Shield volcanoes are mafic. → T ; cinder cones are steep, built of pyroclastics → T'),
   (232,'Stratovolcanoes are produced by many repetitive eruptions. (T/F) → T'),
   (162,'A ___ volcano is built of alternating lava and pyroclastic layers. → composite'),(189,'(same) → composite (andesitic)')],
  img=True, d=1, c='Volcano types')
F('T8-02',8,'MCQ','d) None of the above (aa lava) ; pahoehoe = smooth ropy',
  'Aa: سطح خشن مسنّن. Pahoehoe: سطح أملس حبلي. Pillow lava: لابة تحت الماء (وسائد). Lapilli: فتات 2–64 mm وليس لابة. الخيار الصحيح "aa" غير موجود، فالجواب None of the above.',
  [(4,'13. A lava flow with a surface of rough, jagged blocks and sharp, angular projections is termed ___ lava. a. Pillow b. pahoehoe c. lapilli d. Non of the above')],
  trap='الجواب الصحيح (aa) غير موجود، فاختر "None of the above".', d=2, c='Lava types')
F('T8-03',8,'T/F','TRUE (caldera > 1 km, formed by collapse) ; crater < 1 km',
  'Caldera: منخفض كبير قطره أكثر من 1 km، يتكوّن بانهيار قمة البركان بعد تفريغ غرفة الصهارة. Crater: فوهة صغيرة.',
  [(187,'A caldera is a depression greater than 1 km in diameter. → T'),(64,'Volcanic depressions > 1 km are called ___ → calderas'),
   (17,'Pyroclastic materials: ash < 2 mm, lapilli 2–64 mm, blocks/bombs > 64 mm (online)')], d=1, c='Caldera & pyroclastics')
F('T8-04',8,'Short','Hot spot / mantle plume (intraplate) e.g. Hawaii ; flood basalts ; fissure eruptions',
  'النشاط البركاني داخل الصفيحة (intraplate) سببه mantle plume / hot spot، مثل Hawaii و Yellowstone.',
  [(209,'(Q10) What is meant by intraplate volcanism? Give an example. (3+1 points)'),(64,'Intraplate volcanoes are caused by ___')], c='Intraplate volcanism')

# ---------------- T9 Sedimentary rocks ----------------
F('T9-01',9,'Fill','sorting (NOT sphericity / roundness)',
  'Sorting: درجة تشابه أحجام الحبيبات. Rounding/roundness: تآكل الحواف. Sphericity: قرب الشكل من الكرة. الطالب كتب sphericity وأخذ ✗.',
  [(86,'___ is the degree of similarity in particle size in a sedimentary rock.'),(141,'(same)'),(146,'(same)'),(126,'(same)'),
   (181,'The degree of similarity in grain size is called ___ → sorting')],
  trap='الخلط بين sorting و rounding و sphericity.', d=1, c='Sorting')
F('T9-02',9,'MCQ','Conglomerate (rounded > 2 mm; exam wording "> 4 mm") ; breccia = angular',
  'Conglomerate: حصى مستديرة خشنة. Breccia: فتات زاوي. Sandstone: 1/16–2 mm. Shale: طين ناعم، يتشقق صفائحيًا.',
  [(134,'Sedimentary rock composed of rounded particles > 4 mm is named ___ → conglomerate'),(103,'(same)'),
   (181,'Q14 fill: rock of rounded particles > 4 mm → conglomerate'),
   (196,'Complete table: grain size / sediment / rock (gravel → conglomerate/breccia; sand → sandstone; silt → siltstone; clay → shale)')],
  trap='rounded → conglomerate؛ angular → breccia.', d=1, c='Clastic rock names')
F('T9-03',9,'MCQ','b) physically deposited particles (= detrital/clastic) ; chemical = precipitation',
  'Siliciclastic (detrital): فتات صخري منقول ومترسّب ميكانيكيًا. Chemical: ترسيب من الماء (evaporites مثل halite و gypsum). Biochemical: من بقايا كائنات (limestone, coquina, coal, chert).',
  [(5,'22. Siliciclastic sediments form from ___ a. rapid cooling b. physically deposited particles c. precipitation from sea water d. accumulation of CaCO3 shells'),
   (181,'Gypsum is a ___ sedimentary rock → chemical (evaporite)'),
   (211,'Rock formed from silica precipitates is ___ → chert'),
   (57,'Chemical sedimentary rock that contains loose shell fragments seen by unaided eye → coquina'),(214,'(same)'),
   (184,'Matching: biochemical → limestone ; microcrystalline → chert'),
   (185,'Define: Coal (2 points)')],
  trap='coquina يُصنَّف biochemical في Tarbuck، والسؤال كتب "chemical".', ver=True, c='Clastic vs chemical vs biochemical')
F('T9-04',9,'MCQ-multi','Evaporites form in arid restricted basins: sabkha, salt lakes / playas, lagoons',
  'Evaporites (halite, gypsum) تتكون بتبخر الماء في بيئات جافة مغلقة: sabkha (شائعة في عُمان والخليج)، playa lakes، lagoons.',
  [(26,'Evaporites are deposited in ... (select one or more)'),(121,'(same, Final 2020)'),(168,'(same, Arabic-UI)'),
   (9,'Q8: Eolian → siliciclastic environment (matching)')], ver=True, c='Evaporite environments')
F('T9-05',9,'MCQ','Lithification = compaction + cementation',
  'Lithification: تحوّل الرسوبيات إلى صخر بالانضغاط (compaction) والتلاحم (cementation، بمواد لاحمة مثل calcite و silica و iron oxide). Diagenesis: كل التغيّرات بعد الترسيب.',
  [(196,'Rock cycle: 4 Lithification'),(211,'Wind transports mainly silt (Q13)'),(15,'(online) compaction & cementation')], d=1, c='Lithification')
F('T9-06',9,'T/F','FALSE — smaller pieces → MORE surface area → faster weathering',
  'تكسّر الصخر يزيد المساحة السطحية، فتزيد سرعة التجوية الكيميائية.',
  [(74,'As a rock breaks into smaller pieces, weathering rate increases as less surface area becomes available. (T/F)')],
  trap='نصف العبارة صحيح (increases) والسبب خاطئ (less area).', c='Weathering & surface area')

# ---------------- T10 Metamorphic rocks ----------------
F('T10-01',10,'MCQ','Gneiss > schist > phyllite > slate (high → low grade) ; slate = low grade',
  'ترتيب الدرجة من الأدنى للأعلى: slate ثم phyllite ثم schist ثم gneiss (ثم migmatite). الصخر الأم: shale/mudstone.',
  [(183,'Correct order from highest to lowest grade: a. gneiss, schist, phyllite, slate ...'),(61,'(same, online)'),(223,'(same)'),
   (221,'Low-to-high grade: slate – schist – gneiss (order options)'),
   (181,'Slate is a ___ grade metamorphic rock → low'),
   (221,'The parent rock of very fine-grained shale/mudstone/siltstone metamorphoses to → slate'),
   (186,'Phyllite ... (T/F block)')], d=1, c='Metamorphic grade sequence')
F('T10-02',10,'MCQ','Contact metamorphism → hornfels (non-foliated, in the aureole)',
  'Contact metamorphism: حرارة من صهارة متداخلة، والضغط قليل، فتتكون هالة (aureole) وصخر hornfels غير متورّق. Regional: حرارة + ضغط موجّه على مساحة واسعة، فتنتج صخور متورّقة.',
  [(140,'Hornfels forms by ___ metamorphism'),(132,'(same)'),(46,'(same, online)'),
   (181,'Hornfels forms during ___ metamorphism → contact'),
   (13,'Metamorphic aureole is associated with → contact metamorphism (online)'),(47,'(same)'),(169,'(same, Arabic-UI)'),
   (222,'Shallow crustal rocks metamorphosed due to heat from rising magma → contact'),
   (227,'Contact metamorphism with differential stress gives foliated rocks. (T/F) → F')], d=1, c='Contact metamorphism')
F('T10-03',10,'MCQ','Calcite grains grow larger (recrystallization) ; quartz sandstone → quartzite',
  'Limestone → marble: إعادة تبلور الكالسيت فتكبر حبيباته (بلا تغيير في المعادن). Sandstone → quartzite. Shale → slate.',
  [(79,'What major change occurs during metamorphism of limestone to marble? a. calcite grains grow larger b. dissolved ... c. clays to micas d. quartz and feldspar'),(112,'(same)'),(145,'(same)'),
   (190,'In metamorphism, minerals are recrystallized ... (Test 1 2009)'),
   (183,'All are sedimentary EXCEPT: marble → marble is metamorphic')], d=1, c='Marble & recrystallization')
F('T10-04',10,'MCQ','Foliation = parallel alignment of platy minerals (micas) due to differential stress',
  'Foliation: ترتيب متوازٍ للمعادن الصفائحية (mica) عموديًا على الضغط الموجّه. أنواعه: slaty cleavage (slate)، schistosity (schist، بلورات mica مرئية)، gneissic banding (gneiss، أشرطة فاتحة وداكنة بانفصال المعادن).',
  [(183,'Parallel alignment of mica minerals is termed → foliation'),
   (10,'9.A) Define the metamorphic foliation, and explain how it develops. (4 Points) — student answer about weathering marked ✗'),
   (184,'Matching: light & dark bands → gneiss ; porphyroblast → garnet schist'),
   (127,'Schistosity is ... a. high-grade, segregation b. ... d. planar or layered structure evident'),(87,'(same)'),(91,'(same)'),(216,'(same)'),(224,'(same)')],
  trap='schistosity (medium-high grade, mica مرئي) ≠ gneissic banding (high grade، انفصال المعادن في أشرطة).', ver=True, c='Foliation types')
F('T10-05',10,'T/F','TRUE — agents: heat, pressure (confining & differential), chemically active fluids',
  'عوامل التحول: الحرارة (أهمها)، الضغط المحيط والموجّه، والسوائل النشطة كيميائيًا. التحول = تغيّر المعادن والنسيج (وأحيانًا التركيب) في الحالة الصلبة.',
  [(222,'Agents of metamorphism are heat, pressure and chemically active fluids. (T/F) → T'),
   (221,'Metamorphism = change in mineral and texture, possibly chemical composition. → T'),
   (221,'Temperature plays a key role: minerals become chemically unstable. → T'),
   (14,'Regional metamorphism under high pressure and low temperature produces → slate (online)'),(42,'(same)'),(167,'(same)'),
   (185,'Define: Regional metamorphism (2 points)')], d=1, c='Agents of metamorphism')

# ---------------- T12 Relative dating ----------------
F('T12-01',12,'MCQ','d) Precambrian – Paleozoic – Mesozoic – Cenozoic',
  'ترتيب الدهور والحقب من الأقدم: Precambrian ثم Paleozoic ثم Mesozoic ثم Cenozoic. والعصور: ... Triassic ثم Jurassic ثم Cretaceous، ثم Tertiary (Paleogene + Neogene) ثم Quaternary.',
  [(4,'14. Which of the following shows the right sequence from oldest to youngest? a. Precambrian-Cenozoic-Mesozoic-Paleozoic b. Paleozoic-Mesozoic-Precambrian-Cenozoic c. Precambrian-Mesozoic-Paleozoic-Cenozoic d. Precambrian-Paleozoic-Mesozoic-Cenozoic'),
   (123,'Which sequences are ordered older to younger? Select one or more: Precambrian-Paleozoic-Mesozoic-Cenozoic ; Jurassic-Cretaceous-Tertiary-Quaternary ...'),
   (252,'(copy of final, Q14)'),(39,'(online, same idea)')],
  trap='الطالب اختار (a) وأخذ ✗. احفظ: Pre → Paleo → Meso → Ceno.', d=1, c='Geologic time scale order')
F('T12-02',12,'MCQ','b) Pleistocene (Quaternary, Cenozoic)',
  'الإنسان ظهر في Pleistocene (العصر الرباعي Quaternary، حقب Cenozoic). الديناصورات انقرضت نهاية Cretaceous (~66 Ma).',
  [(98,'The humans first appeared in ___ (select one or more)'),(113,'(same)'),(115,'(same)')],
  trap='Select more: قد يكون Cenozoic و Quaternary صحيحين أيضًا. مفتاح الإجابة غير متوفر.', ver=True, c='Human appearance')
F('T12-03',12,'MCQ','e) Both including fragments and superposition (relative dating principles)',
  'مبادئ التأريخ النسبي: superposition، original horizontality، lateral continuity، cross-cutting relationships، inclusions، faunal succession. Radioactivity = تأريخ مطلق.',
  [(5,'17. Which of the following is related to relative dating? a. Radioactivity b. Including fragments c. Superposition d. All of the above e. Both including fragments and superposition'),
   (190,'In undisturbed layers the oldest is at the bottom: principle of ___ → superposition'),(149,'(same, typed)'),
   (108,'Included fragments in rocks are always older than the rock in which they occur. (T/F) → T'),
   (221,'Faunal succession ... (Spring21)'),(212,'Hutton: uniformitarianism (T)')], d=1, c='Relative-dating principles')
F('T12-04',12,'MCQ','b) They\'re between 27.2 and 68.2 Ma (shale is cut by the volcanics = older than 27.2; baked contact shows granite intruded … check sketch)',
  'نطبق cross-cutting و inclusions: الطبقة التي يقطعها جسم ناري أقدم منه، والطبقة التي تغطيه أحدث منه. هنا وحدة الديناصورات محصورة بين عمري الجسمين الناريين.',
  [(4,'12. The following cartoon sketch shows the relationships between rocks, which include a unit of shale that contains dinosaur bones. The Wheeler Volcanics have been dated at 27.2±0.6 Ma, and the Greenberg Granite is 68.2±2.2 Ma. What is the CLOSEST ESTIMATE of the age of the unit that includes the dinosaur bones?'),
   (253,'(copy of final)')],
  trap='الطالب اختار b وأخذ ✗ على هذه النسخة. اقرأ الرسم: هل الشيل فوق الجرانيت (بدون baked zone) أم يقطعه الجرانيت؟ مفتاح الإجابة غير مؤكد.', ver=True, img=True, c='Cross-cutting + dating sketch')
F('T12-05',12,'Diagram','K: older than 55, younger than 70 ; L, I, E: younger than 55, older than 25? (read sketch) ; J: > 70 Ma ; M: disconformity / erosional surface',
  'سؤال مقطع جيولوجي (6 نقاط): لابة عمرها 70 مليون سنة، وسدود (dikes) أعمارها 55 و25 و2 مليون سنة. حدد عمر كل طبقة بالمقارنة مع ما يقطعها وما يقطعه، ثم نوع سطح عدم التوافق M.',
  [(9,'Q7. geological time: The sketch below represents a geological cross section ... 7.a age of layer K (older/younger than 70;55;25;2) 7.b layers L, I and E 7.c age of layer J 7.d What type of unconformity is represented by surface M?'),
   (251,'(copy of final)')],
  ver=True, img=True, c='Cross-section age bracketing')
F('T12-06',12,'MCQ','Rocks beneath a disconformity are SEDIMENTARY, flat-lying (parallel to the layers above)',
  'Disconformity: سطح تعرية بين طبقات رسوبية متوازية. Angular unconformity: طبقات مائلة/مطوية تحت طبقات أفقية. Nonconformity: صخر ناري أو متحوّل تحت صخر رسوبي.',
  [(221,'Rocks beneath a disconformity are ... (flat-lying sedimentary) — Spring21'),(30,'(same, online)'),(118,'(same, Final 2020)'),(170,'(same)'),(227,'(same)'),(43,'(same)'),
   (198,'Draw: Angular unconformity ; Nonconformity'),
   (11,'10.B) There is a major unconformity within Supersequence ___ and the type of the unconformity is ___')], d=1, c='Unconformity types')
F('T12-07',12,'MCQ','c) Index fossils (widespread, abundant, short time span, easily identified)',
  'Index fossil: انتشار جغرافي واسع، وفرة، عمر قصير، وسهل التمييز. تستخدم للمضاهاة (correlation).',
  [(5,'19. ___ provides an important method of dating and matching rocks of the same age. They are wide spread geographically and limited to a short span of geologic time. a. Angular unconformities b. Inclusions c. Index fossils d. Igneous rocks'),
   (221,'Index fossils = distinctive, abundant, widespread, short span (Spring21)'),(30,'(online)'),(253,'(copy)')], d=1, c='Index fossils')
F('T12-08',12,'MCQ','Thrust (reverse) fault — older rocks pushed over younger',
  'لو كانت الطبقة الأحدث (fossils أحدث) تحت الطبقة الأقدم، فالمبدأ superposition انقلب بصدع دسر (thrust) أو طية مقلوبة.',
  [(83,'Sediment A has younger fossils than B but A is below B — type of contact? → thrust fault'),(110,'(same)'),(40,'(same, online)'),(257,'(same, copy)'),
   (9,'Q8 matching: Thrust faults → older rocks placed on top of younger')], c='Younger-under-older → thrust')

# ---------------- T13 Absolute dating ----------------
F('T13-01',13,'Calc','After n half-lives: remaining = (1/2)^n → 1 HL 50%, 2 HL 25%, 3 HL 12.5%, 4 HL 6.25%',
  'جدول عمر النصف: النسبة الباقية من الأم بعد n عمر نصف = (½)^n. والعمر = n × عمر النصف. ونسبة الابن إلى الأم = (2^n − 1) : 1، فمثلًا 1:7 تعني 3 أعمار نصف.',
  [(3,'Half-life 50,000 years; sample is 200,000 years old → fraction of parent left? → 1/16 (4 HL)'),(254,'(copy)'),
   (6,'Half-life 10,000 years; 12.5% parent left → age? → 30,000 years'),(253,'(copy)'),
   (18,'After 4 half-lives, % parent remaining? → 6.25%'),
   (195,'Parent : daughter ratio 1 : 7, half-life 10,000 years → age? → 30,000 years'),
   (84,'1000 atoms, half-life 50 years; after 200 years how many parent atoms remain? → 62.5 ≈ 62 atoms (4 HL)'),(92,'(same)'),
   (13,'2 billion years old sample, half-life 2.2 BY → slightly less than 1 HL (≈53% left) (online)'),(255,'(copy)')],
  trap='أرقام تتغير. انتبه: "ratio 1:7" يعني 1/8 باقٍ وليس 1/7.', d=2, c='Half-life calculation')
F('T13-02',13,'Diagram','3 HL on graph: read half-life from 50% line (≈1.5–2 My on this graph) then age ≈ 3 × HL',
  'من منحنى التحلل: اقرأ الزمن عند 50% فهذا عمر النصف، ثم اضربه في عدد الأعمار. الطالب كتب 35 وأخذ ✗ (لا يتوافق مع المحور).',
  [(10,'9.C) Use the following graph to answer the following questions (4 Points) — decay curve % Radioactive Parent vs Age (My)'),
   (11,'1. The age of a sample (in millions of years), which has been through three half-lives, is approximately? 2. Write a statement that best reflects the relationship of a radioactive parent atoms and their daughter atoms over time?'),
   (252,'(copy)')],
  trap='اقرأ المحور بدقة؛ العمر بملايين السنين.', ver=True, img=True, c='Decay-curve reading')
F('T13-03',13,'MCQ','a) The atomic number increases by 1 (mass number unchanged)',
  'Beta decay: نيوترون يتحول إلى بروتون + إلكترون، فيزيد العدد الذري 1 والكتلة ثابتة. Alpha: العدد الذري −2 والكتلة −4. Electron capture: العدد الذري −1.',
  [(4,'15. When a beta particle is given off from a nucleus, a. The atomic number increases by 1 b. decreases by 1 c. mass number increases by 1 d. Both atomic and mass number increase by 1'),(252,'(copy)'),
   (179,'Alpha emission decreases atomic number by 2 (quiz)')],
  trap='الطالب اختار (d) — خطأ شائع. الكتلة لا تتغير في beta.', d=2, c='Radioactive decay types')
F('T13-04',13,'T/F','FALSE — absolute (radiometric) dating uses radioactive decay, NOT osmosis',
  'التأريخ المطلق: نظائر مشعة (U-Pb, K-Ar, C-14)، ويعطي عمرًا بالأرقام. C-14 للمواد العضوية الحديثة (< ~70,000 سنة).',
  [(15,'Absolute dating uses reversed osmosis ... (T/F) → F'),(212,'(same, Spring21)'),
   (11,'Write a statement that best reflects the relationship of radioactive parent atoms and their daughter atoms over time → parent decreases, daughter increases (sum constant)')],
  trap='كلمة علمية غريبة (reversed osmosis) تقلب العبارة إلى خاطئة.', c='Absolute dating basics')

# ---------------- T14 Geology of Oman ----------------
F('T14-01',14,'Diagram','C = Tertiary ; B = Hawasina + Semail Ophiolite (with metamorphic sole) ; A = Hajar Supergroup (upper) + pre-Permian basement/Huqf–Haima (lower)',
  'سؤال 10 نقاط في النهائي: أكمل عمود السلاسل العليا (supersequences) في عُمان. A = الرصيف القاري (Hajar Supergroup فوق صخور ما قبل البرمي)، B = النابات المزاحة (Hawasina + Semail Ophiolite + metamorphic sole)، C = رسوبيات الحقب الثالث (Tertiary).',
  [(11,'Q10. Tectono-stratigraphic Sequence of Oman (10 points) 10.A) Fill in the blanks: Supersequence C (Tertiary), Supersequence B (___ / Metamorphic Sole / ___), Supersequence A (___ / ___)'),
   (76,'The super-sequence A in Oman is composed of two major rock groups one of them is the Hajar super group. (T/F)'),
   (124,'Jabal Akhdar core belongs to supersequence ___ (Final 2020)'),(48,'(same, online)')],
  trap='ترتيب Hawasina فوق Ophiolite أو تحته: في الواقع Semail فوق Hawasina. والطالب كتب العكس.', ver=True, img=True, c='Oman supersequences A-B-C')
F('T14-02',14,'Fill','Hawasina (deep-sea sediments obducted onto the Arabian margin)',
  'Hawasina nappes: رسوبيات مياه عميقة (chert راديولاري، وحجر جيري عميق) من قاع Neo-Tethys، دُسرت فوق Hajar Supergroup مع الأفيوليت.',
  [(95,'___ Formation is the main geologic unit in the Oman stratigraphy that comprises ancient deep sea floor sediments obducted ... → Hawasina'),(124,'(same)'),(47,'(same, online)'),(258,'(same)')],
  d=1, c='Hawasina')
F('T14-03',14,'T/F','FALSE — Semail ophiolite = Tethyan OCEANIC lithosphere (crust + upper mantle), obducted ~ Late Cretaceous',
  'الأفيوليت = قطعة من الليثوسفير المحيطي (قشرة + وشاح علوي) من محيط التيثس، أُزيحت فوق الحافة العربية في أواخر الطباشيري.',
  [(75,'The ophiolites of Oman are essentially major parts of the island arc in the ancient Tethys sea. (T/F)'),(100,'(same)')],
  trap='"island arc" بدل "oceanic crust/lithosphere".', ver=True, c='Semail ophiolite nature')
F('T14-04',14,'Fill','Bottom → top: peridotite (harzburgite / mantle) → layered gabbro → sheeted dykes → pillow lavas → (pelagic sediments / chert)',
  'عمود الأفيوليت من الأسفل للأعلى: peridotite ثم Moho ثم gabbro ثم sheeted dykes ثم pillow lava ثم رسوبيات (chert). الطالب كتب العكس (من الأعلى للأسفل) وأخذ نصف الدرجة.',
  [(11,'10.C) Samail Ophiolite is composed of different rocks, they are from bottom to top: ___, ___, ___, ___, ___')],
  trap='"from bottom to top": ابدأ بـ peridotite.', img=True, c='Ophiolite sequence')
F('T14-05',14,'Sketch','Pillow lava: rounded convex TOP, flat/pointed (cusp) BASE that fits into pillows below → indicates way up',
  'الوسائد: سطحها العلوي محدّب مستدير، وقاعدتها تتشكل حسب الوسائد التي تحتها (ذيل مدبّب يتجه للأسفل)، فتدل على الاتجاه الأصلي للأعلى.',
  [(11,'10.D) Pillow lava is good indicator for the right way up. Draw a diagram to explain this statement.')], img=True, c='Pillow lava way-up')
F('T14-06',14,'MCQ','Chromite deposits are in supersequence B (Semail ophiolite), NOT C',
  'الكروميت يوجد في peridotite الأفيوليت، أي في supersequence B.',
  [(48,'Chromites in Oman are found in supersequence ___ (online)'),(122,'(same, Final 2020)'),(169,'(same, Arabic-UI)')], ver=True, c='Oman ore deposits')
F('T14-07',14,'MCQ','Tertiary (Supersequence C) rocks: shallow-marine limestones (e.g. around Muscat / Batinah, Dhofar)',
  'صخور Tertiary في عُمان: حجر جيري بحري ضحل، ترسّب بعد إزاحة الأفيوليت.',
  [(49,'Tertiary rocks in Oman are mainly ... (online)'),(123,'(same, Final 2020)')], ver=True, c='Tertiary of Oman')
F('T14-08',14,'MCQ','Jabal Akhdar core = Supersequence A (pre-Permian + Hajar Supergroup carbonates exposed in a dome window)',
  'جبل أخضر قبة تكشف صخور supersequence A (الحجر الجيري لـ Hajar Supergroup فوق صخور ما قبل البرمي) من تحت النابات.',
  [(124,'Jabal Akhdar core belongs to supersequence ___ (Final 2020)'),(48,'(same, online)')], ver=True, c='Jabal Akhdar')
