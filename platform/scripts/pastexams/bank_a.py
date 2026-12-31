# Curated families of ORIGINAL past-exam questions (topics 1-7).
# Each family = one idea; variants = every original wording with its page (gNNN = global page in the 260-page upload).
# ans = verified answer; ver=True => NEEDS VERIFICATION (answer not certain from sources).
FAM = []
def F(id, t, typ, ans, why, v, trap='', ver=False, d=2, img=False, c=''):
    FAM.append(dict(id=id, topic=t, type=typ, answer=ans, why=why, variants=v, trap=trap, verify=ver, diff=d, image=img, concept=c))

# ---------------- T1 Earth & Solar system ----------------
F('T1-01',1,'MCQ','c) eruption of volcano (is NOT a cause)',
  'أسباب تسخين الأرض المبكرة 3: اصطدام الكويكبات (impacts/accretion)، الانضغاط بالجاذبية (gravitational compression)، التحلل الإشعاعي (radioactive decay). البركان نتيجة للحرارة وليس سببًا لها.',
  [(195,'All the following caused the earth to heat up except: a. impact of falling planetesimals b. compression of rocks due to gravity c. eruption of volcano d. radioactive decay'),
   (176,'The three causes that lead the early earth to heat up are: ___ , ___ , ___'),
   (208,'(Q7) State the three mechanisms that caused the early Earth to heat up? (3 Points)'),
   (245,'State the three mechanism that caused the early Earth to heat up? (copy)')],
  trap='صيغة EXCEPT: يبحث عن الخيار الذي هو نتيجة وليس سببًا.', c='Early Earth heating')
F('T1-02',1,'MCQ','d) cyanobacteria — via photosynthesis',
  'الأكسجين في الغلاف الجوي المبكر جاء من البكتيريا الزرقاء (cyanobacteria) بعملية البناء الضوئي (photosynthesis).',
  [(23,'Oxygen production in the early stages of earth development was mainly because of the a. impact of planetesimals b. Ozone layer in the atmosphere c. increasing heat d. cyanobacteria'),
   (193,'In the early history of Earth Carbon Dioxide was converted to oxygen by early organisms (cyanobacteria) through a process known as ___  → photosynthesis'),
   (157,'Photosynthesis is the process through which cyanobacteria purified the early poisonous atmosphere. (T,F) → T'),
   (176,'Photosynthesis is the process through which cyanobacteria purified the early poisonous atmosphere. ( ) → T'),
   (177,'Photosynthesis is the process through which cyanobacteria purified the early poisonous atmosphere. → T')],
  c='Origin of atmospheric oxygen')
F('T1-03',1,'Fill','solar nebula (nebular theory/hypothesis) — statement is TRUE',
  'نظرية السديم (nebular theory): المجموعة الشمسية تكونت من سحابة دوّارة ضخمة من الغاز والغبار اسمها solar nebula.',
  [(2,'The Earth and the other planets formed at essentially the same time from an enormous rotating cloud called the ___'),
   (15,'The nebular theory proposes that the bodies of our solar system evolved from an enormous rotating cloud called the solar nebula. (T/F)'),
   (212,'The nebular theory proposes that the bodies of our solar system evolved from an enormous rotating cloud called the solar nebula. (T/F)'),
   (176,'The hypothesis that was proposed for the formation of the solar system is known as ___')],
  c='Nebular hypothesis')
F('T1-04',1,'T/F','FALSE — terrestrial (inner) planets are SMALLER and DENSER',
  'الكواكب الداخلية Mercury, Venus, Earth, Mars صخرية صغيرة كثيفة. الخارجية Jupiter, Saturn, Uranus, Neptune غازية كبيرة قليلة الكثافة.',
  [(159,'Terrestrial (inner) planets are larger in size than Jovian (outer) planets. (T,F) → F'),
   (176,'Terrestrial (inner) planets are larger in size than Jovian (outer) planets. → F'),
   (179,'The Terrestrial planets are heavier than the Jovian planets. → F (they are denser, not more massive)'),
   (202,'Terrestrial planets are relatively small and dense. → T'),
   (246,'Terrestrial planets are relatively small and dense. → T (copy)'),
   (250,'Jovian planets are (inner, outer) planets of the solar system. → outer'),
   (10,'9.B) Study the following diagram, label the planets of the solar system, and indicate their two groups. Why they are grouped in this way? (6 points)'),
   (193,'___ is an example of Terrestrial planet. → Mercury / Venus / Earth / Mars'),
   (166,'Earth is one of the gas giant planets. (T/F) → F')],
  trap='heavier ≠ denser: Jupiter أثقل كتلة لكن الأرض أكثف.', img=True, c='Terrestrial vs Jovian planets')
F('T1-05',1,'Fill','Pluto ; orbits ; 8 planets (TRUE)',
  'Pluto لم يعد كوكبًا (dwarf planet). المجموعة الشمسية = الشمس + 8 كواكب. المسارات = orbits.',
  [(193,'___ is no longer considered as one of the Solar System planets. → Pluto'),
   (193,'The planets are revolving around the sun in paths called ___ → orbits'),
   (176,'The circular paths that the planets are revolving through are called ___ → orbits'),
   (157,'The solar system consists of the Sun and 8 planets. (T,F) → T'),
   (177,'The solar system consists of the Sun and 8 planets. → T')], d=1, c='Solar system facts')
F('T1-06',1,'Fill','4.6 billion years (≈4.5–4.6). "4.7 billion" = FALSE',
  'عمر الأرض المقبول ≈ 4.6 مليار سنة. الدكتورة تغيّر الرقم إلى 4.7 في عبارات T/F لتكون خاطئة.',
  [(63,'The currently accepted age of Earth is ___ billion years.'),(162,'The currently accepted age of Earth is ___ billion years.'),
   (189,'The currently accepted age of Earth is ___ billion years.'),
   (159,'The Earth is about 4.7 billion years old and is part of a family of planets and one star known as the solar system. (T,F) → F'),
   (176,'The Earth is about 4.7 billion years old ... → F')],
  trap='رقم معدّل قليلًا (4.7 بدل 4.6) يقلب العبارة إلى False.', d=1, c='Age of Earth')
F('T1-07',1,'Fill','star ; hydrogen and helium (TRUE)',
  'الشمس نجم (star) مكوّن أساسًا من الهيدروجين والهيليوم. والسدم أيضًا أغلبها H و He.',
  [(162,'The sun is a ___, which is made up of the two elements hydrogen and helium.'),(189,'The Sun is a ___, which is made up of the two elements hydrogen and helium.'),
   (179,'The Sun is a star, which is made up of the two elements hydrogen and helium. → T'),
   (211,'What are the two most abundant elements in nebula (gas clouds) in the universe? a. iron and nickel b. nitrogen and oxygen c. oxygen and silicon d. hydrogen and helium → d')], d=1, c='Sun & nebula composition')
F('T1-08',1,'T/F','g157 FALSE (forces reversed) ; g176 TRUE',
  'القوة الطاردة (centrifugal) تدفع الكواكب بعيدًا عن الشمس، والجاذبية (gravity) تشدّها نحوها. العكس خطأ.',
  [(157,'Centrifugal forces pulls planets towards the sun but the gravitational forces pulls them away from the sun. (T,F) → F'),
   (176,'Centrifugal forces pulls planets away from the Sun but the strong gravitational forces keep the planets attracted to the Sun. → T')],
  trap='تبديل الكلمتين towards / away.', c='Planet orbits forces')
F('T1-09',1,'MCQ','b) accretion',
  'Accretion = نمو الأرض بتجمّع الجسيمات والكويكبات (planetesimals). Differentiation = انفصال الأرض إلى طبقات.',
  [(194,'During the formation of the Earth, the planetesimals attracted additional material and continued to grow by the ___ of particles a. differentiation b. accretion c. outgassing d. deformation e. rotation')],
  trap='الخلط بين accretion (نمو) و differentiation (تطبّق).', c='Accretion vs differentiation')
F('T1-10',1,'Fill','differentiation (chemical differentiation) — heavy elements (Fe, Ni) sank to the core',
  'التمايز (differentiation): الأرض انفصلت إلى core و mantle و crust حسب الكثافة. ونتج عنه أيضًا الغلاف الجوي والمائي (outgassing).',
  [(176,'The process by which the Earth was separated into three layers of different chemical composition (core, mantle and crust) is known as ___'),
   (179,'The formation of layered Earth, atmosphere and hydrosphere are believed to be the products of differentiation ... → T'),
   (210,'An important consequence of the early period of chemical differentiation is that heavy elements sank down the ... (T/F) → T'),
   (155,'The earth layering was a result of? a. Earth spinning b. Fractionation during melting c. Condensation after melting d. Evaporation → b'),
   (179,'The Earth originally formed as a relatively cold body of homogenous composition ... (T/F)')],
  c='Differentiation')
F('T1-11',1,'T/F','TRUE (catastrophism); Hutton = uniformitarianism',
  'Catastrophism: تشكّل سطح الأرض بكوارث مفاجئة عالمية. Uniformitarianism (James Hutton): القوانين التي تعمل اليوم عملت في الماضي (الحاضر مفتاح الماضي).',
  [(28,'Catastrophists believed that Earth\'s landscapes were explained as resulting from sudden and worldwide disasters. (T/F) → T'),
   (214,'Catastrophists believed that Earth\'s landscapes were explained as resulting from sudden and worldwide disasters. (T/F) → T'),
   (212,'In Theory of the Earth published in late 1700s, James Hutton stated that the physical, chemical, and biological laws that operate today have also operated in the past. (T/F) → T'),
   (202,'Most geological process occur at very slow rates. → T')], d=1, c='Catastrophism vs uniformitarianism')
F('T1-12',1,'T/F','g044 FALSE (oceans ≈97%) ; g241 TRUE ; g055/g214 FALSE',
  'المحيطات تحتوي ≈97% من ماء الأرض، وليس الغلاف الجوي. الـ hydrosphere يشمل المحيطات والأنهار والمياه الجوفية والجليد.',
  [(44,'The atmosphere represents 97% of all the water on our planet. (T/F) → F'),
   (241,'Over 96 percent of the Earth\'s water can be found in the ocean. (T/F) → T'),
   (55,'The hydrosphere doesn\'t include rivers and the freshwater found underground in the rock. (T/F) → F'),
   (214,'The hydrosphere doesn\'t include rivers and the freshwater found underground in the rock. → F'),
   (188,'The Earth is a major system that includes subsystems that do not interact with each other, e.g. the rock cycle and the water cycle. → F')],
  trap='تبديل اسم الغلاف (atmosphere بدل ocean/hydrosphere) أو نفي (doesn\'t include).', c='Earth spheres')
F('T1-13',1,'T/F','g242 TRUE? (see note) ; g179 FALSE',
  'Physical geology = مكونات الأرض والعمليات على/تحت سطحها. Historical geology = أصل الأرض وتطورها عبر الزمن.',
  [(242,'Physical geology is concerned with earth composition, while Historical geology is concerned with earth\'s origin. (T/F)'),
   (179,'Physical geology is a branch of geology deals with the study of Earth history. → F'),
   (178,'Branch of geology that deals with the understanding of the origin of earth and its development through time is ___ → historical geology')],
  ver=True, c='Physical vs historical geology')
F('T1-14',1,'T/F','TRUE (sedimentary rocks form at Earth\'s surface)',
  'الصخور الرسوبية تتكون عند/قرب سطح الأرض من التجوية والترسيب.', [(243,'Sedimentary rocks always originate at the surface of the geosphere. (T/F)')], ver=True, c='Where sedimentary rocks form')
F('T1-15',1,'T/F','TRUE',
  'Titius–Bode law: بعد كل كوكب عن الشمس ≈ ضعف بعد الكوكب الداخلي الذي قبله (قاعدة تقريبية).',
  [(202,'Titius-Bode Law states that the distance between a planet and the Sun is roughly twice the distance between the Sun and the next inner planet. → T'),(246,'Titius-Bode Law ... (copy)')], ver=True, c='Titius-Bode law')

# ---------------- T2 Plate tectonics ----------------
F('T2-01',2,'MCQ-multi','new crust is created + plates move away from one another + associated with sea-floor spreading',
  'الحد المتباعد (divergent): الصفائح تبتعد، تتكون قشرة محيطية جديدة، ويرتبط بانتشار قاع البحر عند mid-ocean ridge. "crust destroyed" و"moving towards" صفات الحد المتقارب.',
  [(25,'A divergent plate boundary — Select one or more: a. new crust is created ...'),
   (85,'Select one or more: a. new crust is created b. Crust is destroyed c. Associated with sea floor spreading d. plates are moving towards one another e. Plates are moving away from one another'),
   (119,'A divergent plate boundary — a. Associated with sea floor spreading b. Crust is destroyed c. Plates are moving away from one another d. new crust is created e. plates are moving towards one another'),
   (220,'A divergent plate boundary — a. where a crust is destroyed b. where plates are moving away from one another c. is associated with sea floor spreading d. where plates are moving towards one another e. where a new crust is created'),
   (226,'A divergent plate boundary (same, SUM20)')],
  trap='Select one or more: لازم تختار كل الصحيح؛ نفس الخيارات بترتيب مختلف كل مرة.', d=1, c='Divergent boundary features')
F('T2-02',2,'MCQ-multi','d) hydrothermal solutions occur + e) new basaltic ocean is created',
  'عند مراكز الانتشار تتكوّن قشرة محيطية بازلتية جديدة (وليست rhyolitic ولا old)، وتنشط المحاليل الحارة (hydrothermal vents / black smokers).',
  [(69,'At divergent or spreading centres — a. old basaltic ocean is created b. new rhyolitic ocean is created c. old rhyolitic ocean is created d. hydrothermal solutions occur e. new basaltic ocean is created'),
   (225,'At divergent or spreading centres (same options, SUM20)')],
  trap='كلمتان تتغيران: old/new و basaltic/rhyolitic.', ver=True, c='Spreading centres')
F('T2-03',2,'MCQ','Divergent (= constructive) plate boundary',
  'مناطق الصدع الانفصالي pull-apart rift تنتج عن شدّ (tension) عند الحد المتباعد، ويسمى أيضًا constructive.',
  [(37,'Pull-apart rift zones are generally associated with ___ plate boundary. a. Transform b. Divergent c. Constructive d. Convergent'),
   (217,'Pull-apart rift zones are generally associated with ___ plate boundary. a. Divergent b. Constructive c. Transform d. Convergent'),
   (224,'Pull-apart rift zones ... a. Constructive b. Transform c. Convergent d. Divergent'),
   (225,'Pull-apart rift zones ... (SUM20)')],
  trap='Divergent و Constructive اسمان لنفس الحد، وكلاهما في الخيارات (Select one). اختر Divergent. مفتاح الإجابة غير متوفر.', ver=True, c='Rift zones')
F('T2-04',2,'MCQ-multi','west coast of Africa + east coast of the United States (passive margins)',
  'مناطق الاندساس: سواحل اليابان، غرب أمريكا الجنوبية (Andes/Peru-Chile trench)، شرق الكاريبي. سواحل الأطلسي (غرب أفريقيا وشرق أمريكا) حواف خاملة passive، بلا اندساس.',
  [(31,'Major zones of lithospheric plate subduction are located at all of the following except — a. west coast of South America b. along the west coast of Africa c. along the coast of Japan d. along the east coast of the United States e. eastern margin of the Caribbean Sea'),
   (128,'Major zones of lithospheric plate subduction are located at all of the following except (same, Final 2020)'),
   (167,'Major zones of lithospheric plate subduction are located at all of the following except (Arabic-UI exam)')],
  trap='EXCEPT + Select one or more: اختر الحواف الخاملة كلها.', c='Subduction zone locations')
F('T2-05',2,'Calc','85 yr × 2 in/yr × 2.54 cm = 431.8 cm ≈ 4.3 m (d)',
  'القانون: المسافة = العمر × السرعة × 2.54 ÷ 100. نفس السؤال يتكرر بأرقام مختلفة: 82 سنة × 4.7 = 9.79 m؛ 88 × 4.4 = 9.83 m؛ 64 × 3.6 = 5.85 m.',
  [(27,'If you live to be 85 years old how far (in meters) will the average plate move in your lifetime? Assume plate moves 2 inch/year, 1 inch = 2.54 cm'),
   (73,'If you live to be 85 years old ... a. 2.2 b. 1.2 c. 5.4 d. 4.3'),(93,'(same, Final 2020)'),(256,'(same, copy)'),
   (217,'Assuming a plate moves 4.7 inch/year, how far (in meters) will the plate move in your lifetime when you are 82 years old? Answer: ___ → 9.79 m'),
   (219,'Assuming a plate moves 4.4 inch/year, ... when you are 88 years old? → 9.83 m'),
   (225,'Assuming a plate moves 3.6 inch/year, ... when you are 64 years old? → 5.85 m')],
  trap='حوّل inch→cm (×2.54) ثم cm→m (÷100). الأرقام تتغير بين النسخ.', d=2, c='Plate-motion calculation')
F('T2-06',2,'Calc','Area = rate × time (× ridge length if given): 9.4 × 6.6 = 62.04 km² per km of ridge',
  'المساحة المضافة = معدل الانتشار × الزمن × طول الحافة. الخيارات غير مقروءة في الصفحة.',
  [(35,'Sea floor spreading at center of an ocean is taking place at a rate of 9.4 km/year. What will be the increased surface area of the ocean after 6.6 years of continuous and constant spreading?')], ver=True, img=True, c='Spreading-rate calculation')
F('T2-07',2,'MCQ','Pacific plate',
  'أكبر صفيحة اليوم = Pacific (محيطية بالكامل تقريبًا). الصفيحة العربية من الصفائح الصغيرة.',
  [(94,'The largest today\'s plate is the ___ Plate. a. African b. Arabian c. Eurasian d. Pacific'),(116,'(same, other student) a. Eurasian b. Pacific c. African d. Arabian'),
   (173,'The largest tectonic plate is known as ___'),(181,'The largest lithospheric plate is ___ plate.'),
   (158,'The pacific plate is the largest and fastest moving plate. (T,F)'),(247,'The Pacific plate is the largest and ... (copy)')],
  trap='عبارة "largest and fastest": الجزء الأول صحيح؛ الثاني يحتاج تأكيد من شرائح الدكتورة.', d=1, c='Largest plate')
F('T2-08',2,'MCQ','Convergent (continent–continent collision: India + Eurasia)',
  'الهيمالايا ونيبال على حد متقارب قاري–قاري، من تصادم الصفيحة الهندية مع الأوراسية. Zagros = العربية + الأوراسية.',
  [(71,'An earthquake took place along Nepal within Himalaya mountain range which is situated in: a. transform b. conservative c. convergent d. divergent plate boundary'),
   (173,'The Himalayan mountain chain is formed due to collision of ___ plate and ___ plate.'),
   (181,'The Himalayan Mountains were formed due to collision of the ___ plate with the ___ plate.'),
   (204,'The collision of the Indian Plate and Asian Plate resulted in the formation of a) Himalayan b) Appalachian c) Zagros d) Andes Mountains'),(246,'(copy)')], d=1, c='Himalaya collision')
F('T2-09',2,'T/F','TRUE — Red Sea = divergent (young ocean)',
  'البحر الأحمر حد متباعد بين الصفيحتين العربية والأفريقية، مثال على "young ocean stage". الصدع الأفريقي = early rifting، والأطلسي = mature ocean.',
  [(160,'Red sea is an example of divergent plate boundary. (T,F) → T'),(186,'Red sea is an example of divergent plate boundary. → T'),
   (182,'Red sea is formed due to ___ movement of Arabian & African plates a. Divergent b. Convergent c. Transform d. Collision'),
   (181,'Evolution of a mature seafloor spreading passes through successive stages. Early rifting = East African rift valleys; young ocean stage = ___ (Red Sea); mature ocean stage = ___ (Atlantic)'),
   (163,'Evolution of a mature seafloor spreading passes through various successive stages ...')], d=1, c='Red Sea / ocean evolution')
F('T2-10',2,'T/F','FALSE — San Andreas = transform (conservative)',
  'صدع سان أندرياس حد تحويلي (transform)، والقشرة فيه لا تُبنى ولا تُهدم.',
  [(180,'The San Andreas Fault is an example of a divergent plate boundary. → F'),(181,'San Andreas fault is an example of ___ fault. → transform'),
   (9,'Q8 matching: San Andreas Fault is example of → Conservative boundary'),
   (204,'In conservative plate boundary crust is a) created b) destroyed c) neither created nor destroyed')], d=1, c='Transform boundary')
F('T2-11',2,'MCQ','d) subduction of an oceanic plate beneath the western margin of South America',
  'Andes جبال قوسية بركانية فوق اندساس Nazca (محيطية) تحت أمريكا الجنوبية: حد متقارب محيطي–قاري.',
  [(183,'The Andes (South America) Mountains are formed due to a. collision NA–SA b. collision SA–Africa c. subduction of Mediterranean beneath Europe d. subduction of an oceanic plate beneath the western margin of South America'),(251,'(copy)'),
   (9,'Q8: Peru-Chile → Trench ; Nazca Plate → Oceanic plate')], c='Andes / ocean–continent convergence')
F('T2-12',2,'MCQ','c) as far from the mid-Atlantic ridge as you could go',
  'عمر قاع المحيط يزداد كلما ابتعدنا عن الحافة. أقدم الصخور عند الحواف القارية، وأحدثها على محور الحافة.',
  [(183,'If you were given the task of finding oldest submarine rocks in the Atlantic ocean, where would you drill? a. 10 km east of the axis b. directly on the axis c. as far away from the ridge as you could go d. half way'),(251,'(copy)')], c='Age of sea floor')
F('T2-13',2,'MCQ','sea floor spreading',
  'مشروع الحفر في أعماق البحر (Deep Sea/Ocean Drilling Project) أكد أن الرسوبيات والقشرة أحدث قرب الحافة: دليل على انتشار قاع البحر.',
  [(125,'The deep Ocean Drilling Project has yielded important data to confirm a. sea floor spreading b. continental plate density c. ophiolites presence in deep sea d. subduction zones'),(139,'(same, other student)')], d=1, c='Evidence for sea-floor spreading')
F('T2-14',2,'T/F','FALSE — the OLDER (colder, denser) oceanic plate subducts',
  'في التصادم محيطي–محيطي تندس الصفيحة الأقدم لأنها أبرد وأكثف. كلمة always + youngest = خطأ.',
  [(111,'In the oceanic to the oceanic collision, the subducted plate is always the youngest plate. (T/F)'),(137,'(same, other student)')], trap='كلمة "always" + "youngest".', c='Ocean–ocean subduction')
F('T2-15',2,'MCQ','d) collided and welded together',
  'Suture zone = خط التحام قارتين بعد التصادم (مثل Indus-Tsangpo suture في الهيمالايا).',
  [(221,'Suture is the zone where two continents are a. separated and folded b. fractured and pulled apart c. both a and b d. collided and welded together'),(227,'(same)')], d=1, c='Suture zone')
F('T2-16',2,'MCQ','a) MOR + c) Rifting (not convergent) ; for divergent: ocean trenches',
  'المتقارب: خنادق (trenches)، زلازل، براكين. المتباعد: حافة MOR، تصدع (rifting)، زلازل ضحلة، براكين بازلتية. الخنادق لا توجد عند الحد المتباعد.',
  [(130,'Which of the following is not associated with convergent plate boundaries? a. MOR b. Earthquakes c. Rifting d. Ocean trenches e. Volcanism'),
   (3,'Which of the following is not associated with divergent plate boundaries? a. Rifting b. Ocean trenches c. Volcanism d. Earthquakes → b'),
   (158,'Trenches are found at both convergent and divergent plate boundaries. (T,F) → F')],
  trap='صيغة NOT تُعكس بين convergent و divergent في امتحانات مختلفة.', c='Features of each boundary')
F('T2-17',2,'MCQ','Convergent (deep earthquakes > 100 km occur only at subduction zones)',
  'الزلازل العميقة (أكثر من 100 km، حتى ~700 km) تحدث فقط في مناطق الاندساس (Benioff zone).',
  [(150,'Earthquakes that originate at depths greater than 100 km are associated with ___ plate boundaries. a) Convergent b) Divergent c) Transform d) all'),
   (182,'Earthquakes that originate at depths greater than 100 km are associated with ___ plate boundaries. (student chose divergent — marked wrong)'),
   (9,'Q8: Deep earthquakes occur → (convergent / subduction)')], d=1, c='Deep-focus earthquakes')
F('T2-18',2,'MCQ','Violent earthquakes, volcanoes, and subduction',
  'الحد المتقارب = زلازل قوية + براكين + اندساس. الحد المتباعد = شدّ + مراكز انتشار + براكين + صدوع عادية (All of the above).',
  [(150,'A convergent plate boundary is characterized by a) Violent earthquakes, volcanoes, and subduction b) Plates moving away c) Plates sliding past d) Sea floor spreading'),
   (182,'A convergent plate boundary is characterized by ___ (same)'),
   (150,'Which of the following is a characteristic feature of divergent plate boundary? a) Extensional stress b) Spreading centers c) Volcanoes d) Normal faults e) All of the above → e'),
   (183,'Which of following is characteristic feature of divergent plate boundary? a. Extensional stress b. Spreading centers c. Volcanism d. All of the above → d')], d=1, c='Boundary characteristics')
F('T2-19',2,'Short','Divergent: plates move apart / crust created / mostly oceanic ridges ; Convergent: plates move toward / crust destroyed (subduction) / trenches & mountains',
  'جدول مقارنة: الحركة، القشرة (تُبنى / تُهدم)، الإجهاد (شد / ضغط)، الملامح (حافة وصدع / خندق وجبال وأقواس)، الزلازل (ضحلة / ضحلة إلى عميقة).',
  [(185,'D. List three (3) differences between convergent and divergent plate boundaries (6 Points)'),
   (191,'Name any two types of plate boundaries. (4)'),(192,'(related short questions)')], c='Compare boundaries')
F('T2-20',2,'Short','Fit of continents (jigsaw), matching fossils (Mesosaurus, Glossopteris), matching rock types & mountain belts, ancient climates (paleoclimate/glacial evidence)',
  'أدلة Wegener على الانجراف القاري: تطابق السواحل، الأحافير المتشابهة، الصخور والجبال المتطابقة (Appalachians ↔ Caledonian)، والمناخ القديم.',
  [(184,'C. List three evidences proposed by Alfred Wegener to support his continental drift Hypothesis (3 Points)'),
   (160,'Alfred Wegener proposed the hypothesis of continental drift. → T'),
   (3,'Plate tectonics theory is supported by matching mountain ranges across the North Atlantic where the Appalachian are matched on the other side by the a. Rocky b. Andes c. Caledonian d. Ural Mountains → c')], c='Continental drift evidence')
F('T2-21',2,'T/F','Pangaea split ~200 Ma (100 Ma = F); Panthalassa = ocean (F); Earth size constant (F); area created = destroyed (T)',
  'Pangaea بدأت تتفكك قبل حوالي 200 مليون سنة. Panthalassa هو المحيط العالمي الذي أحاط بـ Pangaea. حجم الأرض ثابت لأن ما يُبنى عند الحواف يُهدم عند الاندساس.',
  [(160,'Pangaea started to split into many continents about 100 million years ago. → F'),(186,'(same) → F'),
   (161,'Panthalassa is a super-continent that broke apart 200 million years ago. → F'),
   (160,'Since oceanic crust is continually being produced, the size of Earth is increasing. → F'),(186,'(same) → F'),
   (158,'On average plate area created each year is equal to plate area destroyed each year. → T'),(247,'(copy) → T'),
   (161,'Along subduction zones lithosphere is created and it is balanced by destruction along divergent plate boundaries. → F (reversed)'),
   (160,'The opening of the Atlantic ocean is the result of divergent movement of the South American Plate away from the African Plate. → T'),
   (159,'Atlantic ocean is opening due to sea-floor spreading. → T'),(173,'(same) → T')],
  trap='أرقام معدّلة (100 بدل 200)، وأسماء مبدّلة (ocean ↔ supercontinent)، وأماكن مبدّلة (created ↔ destroyed).', c='Pangaea & plate balance')
F('T2-22',2,'Fill','sea-floor spreading ; divergent boundaries / mid-ocean ridges ; convection currents',
  'آلية بناء القشرة عند الحافة = sea-floor spreading. والمحرك المقترح للصفائح = تيارات الحمل في الوشاح (convection currents)، مع ridge push و slab pull.',
  [(2,'The mechanism responsible for creating the crust at the mid-ocean ridge is referred to as ___'),
   (180,'Sea floor spreading is the mechanism by which new oceanic crust was created in the Atlantic Ocean. → T'),
   (163,'New oceanic crust forms at ___'),(181,'New oceanic crust forms at ___'),
   (181,'The driving mechanism for plate movements is ___ currents. → convection'),
   (180,'The regions where oceanic crust is being consumed are called subduction zones. → T'),
   (160,'Old oceanic crust is destroyed along subduction zones. → T'),(186,'(same) → T')], d=1, c='Sea-floor spreading')
F('T2-23',2,'MCQ-multi','e) alignment of hot-spot island chains (age progression) — also magnetic-stripe pattern gives spreading direction',
  'اتجاه حركة الصفيحة يُعرف من سلسلة الجزر البركانية فوق النقطة الساخنة (مثل Hawaii–Emperor)، فأعمارها تزداد في اتجاه الحركة.',
  [(120,'Which of the following indicates direction of plate motion — a. trend of magnetic reversal patterns b. trend of the earthquakes c. depth of the subducting slab d. trend of oceanic trenches e. alignment of hot springs formed island arcs')],
  ver=True, c='Plate-motion direction')
F('T2-24',2,'T/F','TRUE (Hawaii over a hot spot); FALSE: transform faults run perpendicular to ridge segments',
  'Hawaii جزر بركانية بازلتية فوق نقطة ساخنة، وهو بركان داخل الصفيحة (intraplate). صدوع التحويل تقطع الحافة وتكون عمودية على محورها.',
  [(160,'The Hawaiian Islands formed on top of a hot spot. → T'),(186,'(same) → T'),
   (216,'Hawaii Island is made mainly of ___ a. Granite b. Salts c. Andesite d. Basalt → d'),
   (78,'The transform faults are running parallel to divergent centres. (T/F) → F'),(133,'(same, other student) → F'),
   (209,'(Q10) What is meant by intraplate volcanism? Give an example. (3+1 points)'),
   (64,'Intraplate volcanoes are caused by ___ → hot spots / mantle plumes'),
   (160,'Transform plate boundaries are places where shear stresses dominate. → T'),(186,'(same) → T')], c='Hot spots & transform faults')
F('T2-25',2,'T/F','TRUE (Arabian plate ↔ Zagros collision zone); Eurasian contains Europe + most (not all) of Asia',
  'الصفيحة العربية تصطدم بالأوراسية عند Zagros. Eurasian plate = أوروبا ومعظم آسيا (ليس كل آسيا: الهند والعربية صفائح مستقلة).',
  [(161,'Arabian Plate lies opposite to Zagros collision zone. → T'),
   (158,'The Eurasian plate contains the continent of Europe and all parts of Asia. → F ("all")'),
   (247,'The Eurasian plate contains the continent of Europe and parts of Asia. → T'),
   (246,'Which of the following is not a major plate? a) Pacific b) American c) Eurasian d) Arabian → d')], trap='"all parts" تجعلها خاطئة.', c='Arabian & Eurasian plates')

# ---------------- T3 Earth interior / rock cycle ----------------
F('T3-01',3,'MCQ','c) permits plate motion ; located in the upper mantle',
  'Asthenosphere: طبقة ضعيفة لدنة في الوشاح العلوي، تسمح بحركة الصفائح فوقها، وتنقل موجات P. Lithosphere = القشرة + أعلى الوشاح، وهي صلبة وهشة.',
  [(150,'The asthenosphere a) does not transmit P-waves b) occurs only near subduction zones c) permits plates motion d) is a layer of great strength within the mantle'),
   (183,'The asthenosphere ___ (same options; student chose b — marked wrong)'),
   (153,'The asthenosphere is located a) within the crust b) in the upper mantle c) between mantle and outer core d) at the Moho e) within the outer core → b'),
   (168,'The asthenosphere is mainly comprised of: ... (Arabic-UI exam)'),
   (166,'The crust and part of the upper mantle can be called: a. asthenosphere b. lithosphere c. mantle → b'),
   (180,'The lithosphere comprises the crust and ___ → upper mantle'),
   (56,'Brittle (cool and rigid) rock can be found in the crust, while ductile (hot and weak) rocks can be found in the asthenosphere. → T'),(214,'(same) → T'),
   (161,'The lithosphere has a brittle behavior. → T')], d=1, c='Lithosphere vs asthenosphere')
F('T3-02',3,'MCQ','Iron and nickel',
  'اللب (core) أساسًا Fe + Ni. الخارجي سائل والداخلي صلب. اللب أكثف من الوشاح.',
  [(149,'The two most abundant elements in the Earth\'s core, by weight, are a) Iron and nickel b) Oxygen and silicon c) Carbon and oxygen d) Hydrogen and helium'),(190,'(same, Test 1 2009)'),
   (151,'Earth\'s dense core is thought to consist predominantly of a) Nickel b) Lead c) Iron d) None → c'),
   (159,'The inner core of the earth is solid, the outer core is liquid. → T'),(191,'(same) → T'),
   (250,'The inner core of the earth is in liquid form. (Yes/No) → No'),
   (161,'The mantle is heavier than core. → F')], d=1, c='Core composition & state')
F('T3-03',3,'MCQ','b) mantle and crust',
  'Moho = الحد بين القشرة والوشاح. Gutenberg = الحد بين الوشاح واللب الخارجي (~2900 km). Lehmann = بين اللب الخارجي والداخلي.',
  [(152,'The Moho is the boundary between: a) core and mantle b) mantle and crust c) mantle and outer core d) outer core and inner core'),
   (180,'The discontinuity between the crust and mantle is known as ___ → Moho'),
   (222,'The boundary separating the crust from the underlying mantle is known as Moho scale. (T/F)'),
   (204,'The Gutenberg discontinuity separates between: a) oceanic–continental crust b) mantle–core c) inner–outer core d) crust–upper mantle → b'),
   (210,'The boundary between the lower mantle and outer core at depth of about a. 700 km b. 5100 km c. 100 km d. 2900 km → d'),
   (250,'The bottom of the mantle is 2900 km deep. (Yes/No) → Yes')],
  trap='g222: "Moho scale" — Moho اسمه discontinuity وليس scale، فالكلمة مقصودة لتجعل العبارة خاطئة غالبًا.', ver=True, c='Discontinuities')
F('T3-04',3,'MCQ','B) 40–70 km (continental) ; oceanic ≈ 7 km ; oceanic crust is NOT enriched in K, Na, Si',
  'القشرة القارية سميكة (≈35–70 km) وأقل كثافة، وتركيبها granitic (felsic). القشرة المحيطية رقيقة (≈7 km) وأكثف، وتركيبها basaltic (mafic).',
  [(149,'The approximate thickness of the continental crust is about ...'),(190,'The approximate thickness of the continental crust is about A. 2-5 km B. 40-70 km C. 100-200 km D. 2000-3000 km'),
   (151,'Which statement about the crust is NOT true: a) thinnest layer b) thickest under mountains c) Oceanic crust is enriched in K, Na, Si ... → c'),(244,'(copy)'),
   (159,'Continental crust is thicker and denser than the oceanic crust. → F (thicker but LESS dense)'),
   (179,'The oceanic crust is thin, heavy and composed mainly of Granite. → F (basalt)'),
   (179,'The continental crust is composed mainly of darker elements. → F'),
   (180,'The average continental elevation is ___'),
   (154,'Does lithosphere have thickness of? (≈100 km)')],
  trap='نصف العبارة صحيح والنصف الآخر خاطئ (thicker ✓ لكن denser ✗).', c='Crust types')
F('T3-05',3,'T/F','TRUE — temperature & density (& pressure) increase with depth ; geotherm & geothermal gradient TRUE',
  'Geotherm = تغيّر درجة الحرارة مع العمق، وميله = geothermal gradient. الكثافة والحرارة والضغط تزداد مع العمق.',
  [(159,'Earth\'s interior is characterized by a gradual increase in temperature and density with depth. → T'),(191,'(same, PETM 2006)'),
   (163,'Going from earth\'s surface to interior, density and temperature will ___ → increase'),(181,'(same) → increase'),
   (1,'The change in temperature with depth is known as geotherm, and the slope of the geotherm is called the geothermal gradient. → T')], d=1, c='Interior gradients')
F('T3-06',3,'MCQ','By observing the travel times of seismic waves through the Earth',
  'نعرف تركيب باطن الأرض من سرعات الموجات الزلزالية وانكساراتها ومناطق الظل، وليس من الحفر.',
  [(169,'How have geologists learned about the composition and structure of Earth\'s interior despite never having directly sampled the mantle or core? (options)'),
   (182,'Scientists know about the earth\'s interior layered structure by a. drilling b. observing lava c. observing the travel times of waves generated by large earthquakes d. comparing drill cores from Mars'),
   (208,'Although earthquakes may cause a lot of damage, they are very useful in geology. Give two advantages. (4)')], d=1, c='Seismic study of interior')
F('T3-07',3,'Fill','continental rise',
  'من الشاطئ للمحيط: continental shelf (رصيف) ثم continental slope (منحدر حاد) ثم continental rise (منحدر لطيف عند قاعدة المنحدر) ثم abyssal plain.',
  [(2,'The gently sloping surface at the base of the continental slope is known as the ___'),
   (158,'The base of the continental shelf marks the ocean-continental boundary. (T,F)'),(201,'(same, MID-D)'),(247,'(copy)')],
  trap='عبارة "base of the continental shelf": الحد الحقيقي بين القارة والمحيط عند المنحدر (slope). تحتاج تأكيد.', ver=True, c='Continental margin')
F('T3-08',3,'Diagram','Rock cycle: path labels (weathering → transport/deposition → burial/lithification → metamorphism → melting → crystallization)',
  'دورة الصخور: igneous ← (weathering, erosion, deposition, lithification) ← sedimentary ← (heat & pressure) ← metamorphic ← (melting) ← magma ← (cooling/crystallization) ← igneous.',
  [(164,'Referring to the diagram above, path B is ... (rock-cycle diagram)'),(165,'Referring to the diagram above, path A is ...'),
   (196,'A. Complete the following rock cycle (6 Points): Igneous rocks e.g. ___ ; 1 Weathering 2 ___ 3 ___ 4 Lithification ...'),
   (193,'The processes by which the various rock types can evolve and change over time is called the ___ → rock cycle'),
   (214,'The circle that involves the processes by which one rock changes to another is called the rock cycle. → T'),
   (211,'The rock cycle represents the continuous interactions between igneous, sedimentary and metamorphic ... → T'),
   (194,'One of the three major categories of rock in the rock cycle is a. Granitic b. Sedimentary c. Ultramafic d. Basaltic → b'),
   (179,'Metamorphic and sedimentary rocks may be exposed, weathered and form new metamorphic rocks. → F (they form sediments → sedimentary)'),
   (160,'A rock cycle describes how rocks get transformed and recycle. → T'),(188,'The rock cycle illustrates the origin of the three basic rock types ... → T')],
  img=True, c='Rock cycle')
F('T3-09',3,'T/F','FALSE (likely) — the lower mantle is rigid/strong but still flows very slowly (solid-state convection)',
  'الوشاح كله صلب لكنه يتحرك ببطء شديد (يزحف). الوشاح السفلي أقوى من الـ asthenosphere.',
  [(239,'Lower mantle is rigid layer but it cannot flow. (T/F)')], ver=True, c='Lower mantle')

# ---------------- T4 Deformation ----------------
F('T4-01',4,'Fill','normal (hanging wall moves DOWN) ; reverse = hanging wall UP ; horsts & grabens bounded by normal faults',
  'Normal fault (شد tension): الـ hanging wall ينزل. Reverse/thrust (ضغط compression): الـ hanging wall يصعد. Horst = كتلة مرتفعة، و graben = منخفضة، وكلاهما بين صدوع عادية.',
  [(193,'A(n) ___ fault is one in which the rock above the fault plane moves downward relative to the rock below. → normal'),
   (3,'When the rock above the fault plane moves up relative to the rock below, a ___ fault a. Normal b. strike-slip c. transform d. reverse → d'),
   (193,'Horsts and grabens are bounded by ___ faults. → normal'),
   (158,'An elevated block bounded by extensional faults is known as horst. → T'),(201,'(same) → T'),
   (158,'The block above the fault plane is known as hanging wall. → T'),(201,'(same) → T')], d=1, c='Fault types')
F('T4-02',4,'Diagram','a) NORMAL fault (the reverse-fault answer was marked wrong by the grader)',
  'في الرسم: الكتلة فوق مستوى الصدع (hanging wall) نزلت نسبة للـ footwall → صدع عادي. ارسم سهمين لتتأكد.',
  [(5,'18. While visiting friends in Wilayat Nizwa, last summer, you noticed the following section through rocks in a road cut. Now, you realize that what you saw was nothing but an example of a(n) a. normal fault b. transform fault c. isoclinal fault d. reverse fault')],
  trap='سؤال مبني على رسم، ويستخدم سياقًا عمانيًا (نزوى). الطالب اختار reverse وأخذ ✗.', img=True, ver=True, c='Read a fault diagram')
F('T4-03',4,'MCQ','b) synclines (youngest in the core) ; anticline = oldest in core (TRUE)',
  'Syncline: طية مقعرة للأسفل، أحدث الصخور في مركزها. Anticline: طية محدبة للأعلى، أقدم الصخور في مركزها. Dome = anticline دائري، و basin = syncline دائري.',
  [(195,'Downfolded structures with the youngest strata in the center are called a. anticlines b. synclines c. domes e. monoclines'),
   (204,'If the core of the fold contains the youngest rocks then it is termed: a) Syncline b) Anticline c) Antiform'),
   (33,'When the oldest rock present in the core of the fold, the fold will be called anticline. (T/F) → T'),
   (22,'Broad up-warps circular structure is called: a. basin b. syncline c. dome d. anticline → c'),
   (197,'Which of these indicates that the crust is being compressed or shortened? a. anticlines b. dykes c. sills d. normal faults → a')], d=1, c='Anticline / syncline / dome')
F('T4-04',4,'MCQ','b) inclined ; horizontal axis = non-plunging (TRUE)',
  'Plunging fold: محور الطية مائل. Non-plunging: محورها أفقي.',
  [(194,'In plunging folds the fold axis is a. horizontal b. inclined c. all the above d. none of the above'),
   (158,'Folds with horizontal fold axis are known as non-plunging fold. → T'),(201,'(same) → T')], d=1, c='Plunging folds')
F('T4-05',4,'Fill','axial plane (axial surface) ; inflection points',
  'Axial plane: سطح يقسم الطية إلى نصفين متماثلين تقريبًا. Inflection point: نقطة تغيّر انحناء الطية بين طيتين. Limbs = الجناحان. Hinge = خط أقصى انحناء.',
  [(193,'The surface which divides fold into two equal halves is known as ___'),
   (193,'The ___ are the points where the sense of curvature changes from one fold into the next.')], c='Fold anatomy')
F('T4-06',4,'T/F','TRUE (overturned fold) ; FALSE (inclined vs overfold differ in axial-plane tilt/limb attitude, not interlimb angle)',
  'Overturned fold: الجناحان يميلان في نفس الاتجاه، وأحدهما تجاوز الوضع الرأسي. Interlimb angle يحدد open/tight/isoclinal، وليس inclined/overturned.',
  [(170,'Both limbs of an overturned fold dip in the same direction ... → T'),
   (217,'Both limbs of an overturned fold dip in the same direction, but one has been tilted beyond the vertical. → T'),(222,'(same) → T'),(227,'(same) → T'),
   (158,'The difference between inclined fold and overfold is in the amount of the interlimb angle. → F'),(201,'(same) → F')],
  trap='استخدام مصطلح صحيح (interlimb angle) في مكان خاطئ.', c='Fold classification')
F('T4-07',4,'MCQ','a) listric normal fault',
  'Listric fault: صدع مستوى سطحه مقعر ومنحنٍ، يقل ميله مع العمق. غالبًا normal.',
  [(197,'When the fault plane is curved the fault is known as ___ a. listric normal fault b. thrust fault c. listric reverse fault d. listric strike-slip fault')], c='Listric fault')
F('T4-08',4,'Fill','right-lateral (dextral) and left-lateral (sinistral)',
  'صدوع الانزلاق الأفقي (strike-slip): يمينية dextral أو يسارية sinistral، بحسب اتجاه حركة الكتلة المقابلة عند النظر عبر الصدع.',
  [(193,'Strike slip faults can be classified into ___ and ___'),(180,'Draw: Dextral Fault')], d=1, c='Strike-slip faults')
F('T4-09',4,'Fill','perpendicular (strike ⟂ dip direction)',
  'Strike = خط تقاطع الطبقة مع المستوى الأفقي. Dip = زاوية الميل، واتجاهه عمودي على strike.',
  [(81,'The bed\'s strike is always ___ to its dip.'),
   (180,'The angle of dip is the angle between the horizontal plane and the tilted (bed). → T')], d=1, c='Strike & dip')
F('T4-10',4,'MCQ-multi','All four: confining pressure, temperature, time, rock type',
  'العوامل المؤثرة في تشوّه الصخور: الضغط المحيط، الحرارة، الزمن، نوع الصخر (ومعه السوائل).',
  [(16,'Factors that affect how rocks deform are — a. confining pressure b. temperature c. time d. the type of rock')], d=1, c='Deformation factors')
F('T4-11',4,'MCQ','Tectonic forces ; confining pressure increases ; grains flatten & elongate',
  'Differential/directed stress مصدره القوى التكتونية. الحجم يقل بزيادة الضغط المحيط. في السلوك اللدن (ductile) تتسطح الحبيبات وتستطيل.',
  [(104,'Directed pressure, which produces distortion in rocks, is due to? a. increasing fluid b. tectonic forces c. increasing temperature d. forces built up during burial → b'),
   (88,'The volume of rocks decreases as? a. confining pressure increases b. temperature decreases c. differential pressure decreases d. active fluids interact → a'),(96,'(same, other student) → a'),
   (118,'When rocks exhibit ductile behaviour, their mineral grains tend to? a. variation in texture b. flatten and elongate when subjected to differential stress c. compress lower layers d. none → b'),
   (216,'Compression results in a. initiation of oceans b. crust displaced horizontally c. thinning crust by forming rift d. thickens the crust by forming mountains → d'),
   (222,'Tectonic processes are processes that deform Earth\'s crust to create major structural features, such as folds, faults and joints. → T'),
   (167,'Vertical displacements along dip-slip faults tend to produce long, low cliffs called fault scarps. → T')], c='Stress & strain')
F('T4-12',4,'Sketch','Draw & label: normal, reverse, dextral fault, graben, anticline, syncline, overfold, angular unconformity, nonconformity',
  'ارسم كل شكل: (1) مستوى الصدع، (2) سهمين للحركة، (3) تسمية hanging wall و footwall، (4) طبقات مرقّمة، (5) نوع الإجهاد.',
  [(198,'Q. Draw and label simple diagrams to illustrate the following (6 Points): Normal fault; Angular unconformity; Nonconformity; Reverse fault; Syncline; Overfold'),
   (180,'E- Draw the following: 1- Normal Fault 2- Reverse Fault 3- Dextral Fault 4- Graben Structure 5- Anticline 6- Overfold'),
   (204,'(drawing) Normal Fault: where the hanging wall moves down relative to footwall ...')], img=True, c='Structure sketches')
F('T4-13',4,'Diagram','Amplitude = half crest-to-trough height ; wavelength = crest-to-crest distance ; describe fold by axial-plane dip, axis plunge, interlimb angle',
  'سؤال رسم في النهائي: (A) احسب amplitude و wavelength من المقياس. (B) صِف الطيتين بميل axial plane و fold axis و interlimb angle. (C) سمِّ عناصر التركيب ونوع القوى ونوع الحد.',
  [(7,'Q5. Study the following diagrams (11 points): 5.A Determine the amplitude and wavelength of the folds below (2 points); 5.B Describe the 2 folds below based on their axial plane dip, fold axis, and interlimb angle (3 points)'),
   (8,'5.C label the following structural elements on the sketches, determine the type of structure and the nature of forces in each case. In which type of plate boundaries you expect to find these structures (6 points)'),
   (196,'20. What kind of situation do you see here? a. Folds and a normal fault produced by compressional stress b. Folds and a reverse fault produced by compressional stress c. Thrust fault d. Folds associated with graben structure')],
  img=True, ver=True, c='Fold & fault diagram analysis')

# ---------------- T5 Earthquakes ----------------
F('T5-01',5,'MCQ','logarithmic',
  'مقياس ريختر لوغاريتمي: كل درجة = 10× في سعة الموجة، و ≈32× في الطاقة.',
  [(59,'The scale used in Richter scale is a. arithmatic b. linear c. exponential d. logarithmic'),(70,'(same) a. linear b. logarithmic c. exponential d. arithmatic'),
   (80,'(same) a. logarithmic ...'),(82,'(same, other student)'),(217,'(same, SUM20)'),
   (209,'What is the scale used to measure earthquake magnitude? (Richter scale)')],
  trap='الخيار exponential مشتّت قريب.', d=1, c='Richter scale type')
F('T5-02',5,'MCQ','≈32× (≈30-fold) energy per whole unit; 10× amplitude',
  'زيادة درجة واحدة في ريختر = 10× سعة الموجة، و ≈32× الطاقة. عبارة "10 times energy" خاطئة، و"32 times energy" صحيحة.',
  [(183,'Going up one whole unit on the Richter scale represents about a. 10-fold increase in energy b. 30-fold increase in energy c. 10-fold increase in damage d. 10-fold increase in P wave amplitude → b'),
   (160,'An earthquake measuring 6 on the Richter Scale will release 32 times more energy than an earthquake of magnitude 5. → T'),(186,'(same) → T'),
   (170,'In Richter scale an earthquake of a magnitude 6 will have an energy 10 times greater than an earthquake of magnitude 5. → F'),
   (173,'The energy released due to a 4 magnitude earthquake ... (fill)'),
   (181,'The Richter scale is based on measuring the ___ of the largest seismic wave recorded on a seismograph. → amplitude')],
  trap='خلط 10× (سعة) و 32× (طاقة).', c='Magnitude & energy')
F('T5-03',5,'MCQ-multi','b) compressional + d) propagate parallel to the direction of movement',
  'موجات P (primary): ضاغطة (compressional / push-pull)، تهتز موازية لاتجاه الانتشار، الأسرع، وتمر في الصلب والسائل. موجات S عرضية (transverse)، عمودية، ولا تمر في السائل.',
  [(60,'Primary waves — Select one or more: a. propagate perpendicular to the direction of movement b. are called compressional waves c. are called transverse waves d. propagate parallel to the direction of movement'),
   (66,'Primary waves (same, Final 2020)'),(220,'Primary waves (same, SUM20)'),(225,'Primary waves (reordered)'),
   (181,'The ___ waves shake rocks by oscillating at right angle to the direction of wave travel. → S')], d=1, c='P vs S waves')
F('T5-04',5,'T/F','TRUE (intensity = damage-based, Mercalli)',
  'Intensity (Modified Mercalli) تعتمد على الضرر والشعور في مكان معيّن. Magnitude (Richter) = الطاقة، رقم واحد للزلزال.',
  [(68,'The scale of earthquake intensity uses observed property damage to estimate the amount of ground shaking at a particular location. (T/F)'),
   (172,'(same, Arabic-UI exam)'),(222,'(same, SUM20)'),
   (3,'The degree of earthquake shaking at a given locale based on the amount of damage is a measurement referred to as a. intensity b. displacement c. stress d. magnitude → a'),
   (219,'The amount of damage to human-made structures attributable to the vibrations depends on several factors, including (select more): a. duration of vibrations b. intensity c. nature of the material on which structures rest d. building materials and construction practices e. the structure age → a, b, c, d')],
  d=1, c='Intensity vs magnitude')
F('T5-05',5,'MCQ','d) No (direct P or S) waves ; P-wave shadow zone = 103°–142° (103°–180° = FALSE)',
  'منطقة ظل P: من 103° إلى 142° (لأن اللب السائل يكسر الموجات). منطقة ظل S: من 103° إلى 180° (لأن S لا تمر في السائل). محطة عند 140° لا تسجل P ولا S.',
  [(4,'16. If a seismic recording station is in the 103° to 142° shadow zone of a particular earthquake, which waves will be recorded from the earthquake: a. Only P-waves b. Only S-waves c. Both d. No waves'),
   (158,'The P-wave shadow zone range in between 103° and 180°. → F'),(201,'(same) → F'),
   (160,'If a seismic recording station is in the 140° S-wave shadow zone of an earthquake, both P-waves and S-waves will not be recorded. → T'),(186,'(same)'),
   (184,'A. What is a seismic "S-Wave Shadow Zone"? What does it tell us about the Earth\'s internal composition? (3 Points) → outer core is liquid'),
   (161,'S-waves can propagate in the outer core and mantle. → F')],
  trap='خلط مدى ظل P (103–142) ومدى ظل S (103–180).', ver=True, c='Shadow zones')
F('T5-06',5,'T/F','FALSE — seismographs (seismometers) are the instruments; seismograms are the records',
  'Seismology = علم الموجات الزلزالية. Seismograph = الجهاز. Seismogram = الورقة/التسجيل.',
  [(72,'Seismology is the study of earthquake waves; seismograms are instruments that record these waves. (T/F)'),(222,'(same, SUM20)')],
  trap='كلمة واحدة مبدّلة: seismogram بدل seismograph.', c='Seismograph vs seismogram')
F('T5-07',5,'Fill','focus (hypocenter) ; epicenter = point on surface above focus',
  'Focus: نقطة بدء الكسر داخل الأرض. Epicenter: النقطة فوقها مباشرة على السطح. الطاقة تنطلق من البؤرة وليس من المركز السطحي.',
  [(114,'The ___ is the point at which earthquake is generated. → focus'),
   (181,'The point of the first release of energy that causes an earthquake is called ___ whereas its equivalent point on the earth\'s surface is called ___'),
   (158,'During an earthquake energy is released from the epicenter point. → F'),(173,'(same) → F'),
   (200,'Draw a figure with labels showing different earthquake parameters as discussed in the class. (4 Points)')],
  trap='استبدال focus بـ epicenter.', d=1, c='Focus vs epicenter')
F('T5-08',5,'T/F','FALSE — surface waves are slowest and arrive AFTER S ; L-waves travel along the surface (F)',
  'ترتيب الوصول: P ثم S ثم surface waves (L / Rayleigh). موجات السطح أبطأ وأكثر تدميرًا. Rayleigh: حركة إهليلجية تراجعية (retrograde).',
  [(158,'Surface waves are the slowest seismic waves and are seen on a seismogram to arrive before secondary waves. → F'),(201,'(same) → F'),
   (159,'L-waves travel through the body of the earth. → F'),(173,'(same) → F'),
   (160,'S-waves travel faster than P-waves. → F'),(186,'(same) → F'),
   (152,'The slowest wave type is: a) Shear b) Compressional c) Surface waves d) None → c'),
   (161,'Rayleigh waves particle motion forms an elliptical retrograde motion. → T'),
   (64,'Maximum damage in earthquakes is caused by ___ waves → surface'),
   (171,'Body waves are seismic waves that: a. spread out from the focus in all directions ... (Arabic-UI)'),
   (32,'S-waves particle motion: a. one motion up and down vertical to propagation b. one motion side to side c. two motions d. none'),(172,'The S-waves comprised of: (same)')],
  trap='جزء من العبارة صحيح (slowest) والآخر خاطئ (arrive before S).', ver=False, c='Seismic wave behaviour')
F('T5-09',5,'Diagram','≈ M 3 (line from 100 km on distance scale to 1 mm on amplitude scale)',
  'استخدام nomogram ريختر: صل بين المسافة (أو S–P) والسعة بخط مستقيم، واقرأ magnitude من التقاطع. بالحساب: ML ≈ log(1) + 3·log(8·10 s) − 2.92 ≈ 2.8 ≈ 3.',
  [(67,'On the above Richter scale diagram, determine the Richter magnitude (ML) for an earthquake at 100 kilometers distance with maximum amplitude of 1 millimeter.'),(223,'(same, SUM20)')],
  img=True, ver=True, c='Richter nomogram')
F('T5-10',5,'MCQ','c) Recording the delay time between P-wave and S-wave',
  'المسافة إلى المركز السطحي تُحسب من الفرق S–P (كلما زاد الفرق زادت المسافة). تحديد الموقع يحتاج 3 محطات (triangulation).',
  [(182,'The distance to the epicenter of an earthquake is calculated by a) arrival time of all waves b) arrival of surface waves c) delay time between P-wave and S-wave d) none'),
   (200,'QUESTION 7 (5 Points): From a record of an earthquake arrival times were read ... Calculate (i) S-P time difference, (ii) epicentral distance and (iii) origin time. Use Vp = 500 km/min and Vs = 300 km/min.')], c='Locating earthquakes')
F('T5-11',5,'T/F','TRUE (mostly along plate boundaries) ; "most away from boundaries" = FALSE ; ocean quake → tsunami',
  'أغلب الزلازل على حدود الصفائح: الاندساس، الحواف، صدوع التحويل. الزلزال تحت المحيط يولّد tsunami.',
  [(158,'Earthquakes occur mostly along plate boundaries i.e. at subduction zone, mid-oceanic ridges and transform faults. → T'),(201,'(same) → T'),
   (160,'Most of earthquakes are located away from plate boundaries. → F'),(186,'(same) → F'),
   (151,'If an earthquake occurs in the ocean it would generate a) aftershock b) foreshocks c) tremors d) tsunami → d'),
   (207,'Essay: What is an earthquake? What happens in the focal region that causes an earthquake? (4 Points) → elastic rebound')], d=1, c='Earthquake distribution')
