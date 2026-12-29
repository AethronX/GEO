"""Builds exam-prep/question-bank/questions.json from the two practice collections.

Source A = "Final_exam_Geology_important_questions.pdf" (practice collection, no years)
Source B = "Geology_MCQ_Final_Complete.pdf" (practice collection, no years)
Neither is treated as an independent historical exam.

Fields per item: id, topic, type, difficulty, q, options, answer, why, trap, src, dup_of, flags, conf
type: mcq | multi | tf | fill   (labelling/matching/drawing/short live in generated sets)
conf: high = textbook-standard fact · medium = wording ambiguity · low = source corrupted / disputed
"""
import json, pathlib

T = {1:"Introduction & Origin of the Earth",2:"Continental Drift & Plate Tectonics",3:"Rock Cycle & Earth Internal Structure",
     4:"Geological Structures",5:"Earthquakes & Earth's Interior",6:"Minerals",7:"Igneous Rocks",8:"Volcanoes & Igneous Activity",
     9:"Sedimentary Rocks",10:"Metamorphic Rocks",12:"Relative Dating",13:"Absolute Dating",14:"Geology of Oman"}

Q = []
def add(id, topic, typ, q, answer, why, src, options=None, trap="", dup=None, flags="", conf="high", diff=2):
    Q.append(dict(id=id, topic=topic, topic_title=T[topic], type=typ, difficulty=diff, q=q, options=options or [],
                  answer=answer, why=why, trap=trap, src=src, dup_of=dup, flags=flags, conf=conf))

# ---------------- Source A — Multiple choice ----------------
M = add
M("A-M01",6,"mcq","The mineral calcite has the chemical formula",
  "a","Calcite is calcium carbonate, CaCO₃.","A Q1",["CaCO3","CaSO4","CaCl2"],"CaSO₄ is anhydrite/gypsum (sulfate).",diff=1)
M("A-M02",6,"mcq","The silicon atom is","b","Si⁴⁺ is small; four large O²⁻ ions surround it in the SiO₄ tetrahedron.","A Q2",
  ["Larger than the oxygen atom","Smaller than the oxygen atom","The same size as the oxygen atom"])
M("A-M03",6,"mcq","Mineral cleavage describes the way in which a mineral","c","Cleavage = breaking along planes of weak bonding.","A Q3",
  ["Reacts with acid","Becomes a powder","Breaks"],"'Becomes a powder' = streak.",diff=1)
M("A-M04",7,"mcq","Porphyritic texture in igneous rocks describes","a","Phenocrysts (large) in a fine groundmass → two-stage cooling.","A Q4",
  ["Large crystals in a fine-grained matrix","Rounded 'bubbles' in a volcanic rock","A very coarse-grained igneous rock"],"Bubbles = vesicular; very coarse = pegmatitic.")
M("A-M05",7,"mcq","The main minerals in gabbro are","a","Gabbro (mafic) = Ca-plagioclase feldspar + pyroxene.","A Q5",["Pyroxene and feldspar","Quartz and feldspar","Amphibole and feldspar"],"Amphibole + feldspar = diorite.")
M("A-M06",7,"mcq","The main minerals in granite are","b","Granite (felsic) = quartz + K-feldspar (± mica).","A Q6",["Pyroxene and feldspar","Quartz and feldspar","Amphibole and feldspar"],diff=1)
M("A-M07",9,"mcq","An evaporite is a","c","Evaporites (rock salt, gypsum) precipitate from evaporating water → chemical.","A Q7",["Clastic sediment","Biogenic sediment","Chemical sediment"])
M("A-M08",10,"mcq","During regional metamorphism, high pressures and low temperatures produce","a","Low grade → slate.","A Q8",["slate","schist","gneiss"])
M("A-M09",10,"mcq","During regional metamorphism, high pressures and high temperatures produce","c","High grade → gneiss.","A Q9",["Slate","Schist","Gneiss"])
M("A-M10",10,"mcq","A metamorphic aureole is formed during","b","Aureole = zone of contact (thermal) metamorphism around an intrusion.","A Q10",["Regional metamorphism","Contact metamorphism","Melting"])
M("A-M11",12,"mcq","Basic principle: 'in a sequence of sedimentary beds, the oldest bed is at the bottom and youngest is at the top'",
  "d","This is the Law of Superposition.","A Q11",["Catastrophism","Succession","Uniformitarianism","Superposition"],"Uniformitarianism = present is the key to the past.",
  flags="Original option letters printed as a,b,a,b; re-lettered a–d here.")
M("A-M12",10,"mcq","Metamorphic rocks are those that","a","Metamorphism = solid-state recrystallization by heat, pressure, fluids — no melting.","A Q12",
  ["Have been recrystallized from other rocks by heat and pressure","Have been melted from other rocks and recrystallized again",
   "Formed by recrystallization of minerals from salt-rich solutions","Formed from cementation and compaction of old soils","None of the above"],"Melting → igneous, not metamorphic.")
M("A-M13",3,"mcq","The two most abundant elements in the Earth's core, by weight, are","a","Core = iron–nickel alloy.","A Q13",["Iron and nickel","Oxygen and silicon","Carbon and oxygen","Hydrogen and helium"],"O and Si dominate the crust.",diff=1)
M("A-M14",3,"mcq","The approximate thickness of the continental crust is about","b","Continental crust ≈ 35–40 km average, up to ~70 km under mountains; oceanic ≈ 7 km.","A Q14",
  ["2-5 km","40-70 km","100-200 km","2000-3000 km"])
M("A-M15",6,"mcq","An atom that has 20 protons and 20 neutrons in its nucleus has this atomic number","a","Atomic number = number of protons = 20 (mass number = 40).","A Q15",["20","40","400","Cannot be determined"],"40 is the mass number.")
M("A-M16",8,"mcq","The viscosity of a magma is determined by all of the following EXCEPT","b","Viscosity depends on silica, temperature and dissolved gas — not the age of the parent material.","A Q16",
  ["Water and other gas content","Age of parent material","Silica content","Temperature"])
M("A-M17",3,"mcq","The asthenosphere ______","c","Weak, partly plastic upper-mantle layer on which lithospheric plates move.","A Q17",
  ["Does not transmit P-waves","Occurs only near subduction zones","Permits plate motion","Is a layer of great strength within the mantle"],"It is WEAK, not strong; P-waves do pass.")
M("A-M18",5,"mcq","Earthquakes that originate at depths greater than 100 km are associated with ______ plate boundaries.","a","Intermediate and deep earthquakes occur along subducting slabs (Wadati–Benioff zones).","A Q18",
  ["Convergent","Divergent","Transform","Convergent, divergent and transform"])
M("A-M19",2,"mcq","A convergent plate boundary is characterized by ______","a","Plates collide: subduction, volcanic arcs, strong earthquakes.","A Q19",
  ["Violent earthquakes, volcanoes, and subduction","Plates moving away from one another","Plates sliding past each other","Sea floor spreading"],diff=1)
M("A-M20",2,"mcq","Which of the following is a characteristic feature of a divergent plate boundary?","e","Tension → normal faults, spreading centres, basaltic volcanism.","A Q20",
  ["Extensional stress","Spreading centers","Volcanoes","Normal faults","All of the above"])
M("A-M21",8,"mcq","The two dominant gases in most magmas are","c","Water vapour (~70%) and CO₂ dominate volcanic gases.","A Q21",["Hydrogen and helium","Hydrogen and oxygen","Steam (H2O) and carbon dioxide","Oxygen and carbon dioxide"])
M("A-M22",5,"mcq","If an earthquake occurs in the ocean it would generate ______","d","Sudden sea-floor displacement → tsunami.","A Q22",["Aftershock","Foreshocks","Tremors","Tsunami","Hypo shocks"],diff=1)
M("A-M23",3,"mcq","Which statement about the crust is NOT true?","c","Continental (granitic) crust is enriched in K, Na, Si; oceanic crust is basaltic (Fe, Mg, Ca).","A Q23",
  ["It is the thinnest major layer","It is thickest where prominent mountains exist","Oceanic crust is enriched in K, Na, Si","Continental rocks are compositionally different from oceanic rocks"])
M("A-M24",3,"mcq","Earth's dense core is thought to consist predominantly of ______","c","Mostly iron (with some nickel).","A Q24",["Nickel","Lead","Iron","None of the above"],diff=1)
M("A-M25",5,"mcq","If an earthquake occurs in the ocean it would generate ______","d","See A-M22.","A Q25",["Aftershocks","Foreshocks","Tremors","Tsunami","Hypo shocks"],dup="A-M22")
M("A-M26",3,"mcq","Which statement about the crust is NOT true?","c","See A-M23.","A Q26",["It is the thinnest major layer","It is thickest where mountains exist","Oceanic crust is enriched in K, Na, Si","Continental rocks differ compositionally from oceanic rocks"],dup="A-M23")
M("A-M27",3,"mcq","Earth's dense core is thought to consist predominantly of ______","c","See A-M24.","A Q27",["Nickel","Lead","Iron"],dup="A-M24")
M("A-M28",3,"mcq","The Moho is the boundary between the ______","b","Mohorovičić discontinuity = crust/mantle boundary.","A Q28",["core and mantle","mantle and crust","mantle and outer core","outer core and inner core","low velocity zone and inner core"],diff=1)
M("A-M29",5,"mcq","The slowest wave type is","c","Surface waves are slowest; P fastest, S intermediate.","A Q29",["Shear waves","Compressional waves","Surface waves","None of the above"])
M("A-M30",6,"mcq","An example of a non-silicate mineral is","e","Olivine, pyroxene, feldspar and mica are all silicates.","A Q30",["Olivine","Pyroxene","Feldspar","Mica","None of the above"])
M("A-M31",5,"mcq","The slowest wave type is","c","See A-M29.","A Q31",["Shear waves","Compressional waves","Surface waves","None of the above"],dup="A-M29")
M("A-M32",6,"mcq","An example of a non-silicate mineral is","e","See A-M30.","A Q32",["Olivine","Pyroxene","Feldspar","Mica","None of the above"],dup="A-M30")
M("A-M33",6,"mcq","The resistance of minerals to abrasion (scratching) is known as","b","Hardness (Mohs scale).","A Q33",["Cleavage","Hardness","Streak","Conchoidal fracture","None of the above"],diff=1)
M("A-M34",3,"mcq","The asthenosphere is located ______","b","Upper mantle, below the lithosphere (~100–350 km).","A Q34",["Within the crust","In the upper mantle","Between the mantle and outer core","At the Moho","Within the outer core"])
M("A-M35",3,"mcq","The Moho is the boundary between the ______","b","See A-M28.","A Q35",["core and mantle","mantle and crust","mantle and outer core","outer core and inner core","low velocity zone and inner core"],dup="A-M28")
M("A-M36",7,"mcq","Which of the following shows the correct order?","d","If the order is increasing silica (mafic → felsic): basalt, andesite, rhyolite (d). If decreasing silica, (b) rhyolite, andesite, basalt. The stem does not state the criterion.","A Q36",
  ["Basalt, rhyolite, andesite","Rhyolite, andesite, basalt","Andesite, rhyolite, basalt","Basalt, andesite, rhyolite"],"Both b and d are valid orders; a and c are never correct.",
  flags="Stem omits the ordering criterion; handwritten mark next to (d).",conf="medium")
M("A-M37",6,"mcq","Which of these minerals can store (carbon) dioxide?","b","Calcite (CaCO₃) locks up CO₂ as carbonate.","A Q37",["Orthoclase","Calcite","Talc","Diamond"],flags="Stem reads 'store dioxide' — 'carbon' missing.",conf="medium")
M("A-M38",6,"mcq","Which mineral of these is a non-silicate?","b","Hematite Fe₂O₃ is an oxide.","A Q38",["Quartz","Hematite","Plagioclase","Pyroxene"])
M("A-M39",3,"mcq","Compared with the crust, the mantle is enriched in","a","Mantle (peridotite) is richer in Fe and Mg than the crust. (Oxygen is the most abundant element by weight, but it is not 'enriched' relative to the crust.)","A Q39",["Fe","K","Na","O"],"K and Na are crustal (felsic) elements.",flags="Stem says only 'enriched in' — comparison base unstated.",conf="medium")
M("A-M40",8,"mcq","Calderas are landforms related to","d","A caldera forms when a volcano's summit collapses into the emptied magma chamber.","A Q40",["Ocean","Eroded volcanoes","Mountains","Collapsed volcanoes"],"Eroded volcano remnant = volcanic neck.")
M("A-M41",6,"mcq","Order of hardness of topaz, quartz and corundum (hardest first)","a","Mohs: corundum 9 > topaz 8 > quartz 7.","A Q41",["Corundum, topaz, quartz","Topaz, quartz, corundum","Topaz, quartz, corundum (dup option)","Quartz, topaz, corundum"],flags="Options b and c are identical in the source.")
M("A-M42",3,"mcq","The lithosphere has a thickness of about","a","Lithosphere ≈ 100 km average (thicker, up to ~200+ km, under old continents). 200 km is the only plausible option.","A Q42",["200 km","7 km","7000 km","70000 km"],"7 km = oceanic crust only.",flags="No option equals the usual ~100 km average.",conf="medium")
M("A-M43",8,"mcq","Shield volcanoes pour out lava that is","c","Basaltic: low silica, low viscosity, gentle effusive eruptions.","A Q43",["High viscosity","High in gases","Low in silicon","High in silicon"])
M("A-M44",6,"mcq","An example of polymorph minerals is","c","Polymorphs = same composition, different structure: diamond and graphite (both C).","A Q44",["Coal and graphite","Quartz and feldspars","Diamond and graphite","Silica minerals"],"Coal is a rock, not a mineral.")
M("A-M45",10,"mcq","Which of the following is NOT a metamorphic rock?","b","Quartz is a mineral; quartzite is the metamorphic rock.","A Q45",["Marble","Quartz","Quartzite","Slate"],diff=1)
M("A-M46",1,"mcq","Earth's layering was a result of","b","Density differentiation while early Earth was largely molten: iron sank to form the core, lighter silicates rose.","A Q46",["Earth spinning","Fractionation during melting","Condensation after melting","Evaporation"],"The textbook term is 'differentiation'.",conf="medium")
for n,(a,b) in {47:("A-M19",2),48:("A-M20",2),49:("A-M21",8),50:("A-M17",3),51:("A-M18",5)}.items():
    o=[x for x in Q if x["id"]==a][0]; M(f"A-M{n}",o["topic"],"mcq",o["q"],o["answer"],f"See {a}.",f"A Q{n}",o["options"],dup=a)

# ---------------- Source A — True / False ----------------
TF = [
(1,1,"F","The Earth is a major system that includes subsystems that do not interact with each other (e.g., rock cycle and water cycle).","Earth's subsystems (geosphere, hydrosphere, atmosphere, biosphere) constantly interact.","",""),
(2,1,"T","The inner (terrestrial) planets are generally smaller and denser than the outer (Jovian) planets.","Terrestrial = small, rocky, dense; Jovian = large, gaseous, low density.","",""),
(3,1,"T","Uniformitarianism: processes operating today also operated the same way in the past.","'The present is the key to the past' (Hutton).","",""),
(4,1,"F","Catastrophism states that geological processes requiring long time shaped Earth's landscapes.","Catastrophism = sudden, short-lived catastrophes shaped Earth. Long, slow processes = uniformitarianism.","Definitions swapped.",""),
(5,1,"T","A theory is a well-tested and widely accepted view that best explains certain observations.","Definition of a scientific theory.","",""),
(6,3,"T","As defined by composition, Earth's internal structure consists of core, mantle and crust.","Compositional layers: crust, mantle, core (physical layers: lithosphere, asthenosphere, mesosphere, outer/inner core).","",""),
(7,3,"T","Earth's outermost layer, consisting of the crust and upper mantle, is called the lithosphere.","Lithosphere = crust + uppermost (rigid) mantle.","Not the whole mantle.",""),
(8,3,"T","The rock cycle illustrates the origin of the three rock types and processes that transform one into another.","Definition of the rock cycle.","",""),
(9,3,"T","Weathering is the process by which rocks break down in place to produce soils and sediments.","Weathering = in-place breakdown (erosion = removal/transport).","",""),
(10,6,"T","Atoms of the same element with different numbers of neutrons are isotopes.","Same protons, different neutrons → isotopes (basis of radiometric dating).","",""),
(11,6,"F","Sodium is a positive ion because it requires only one electron to complete its outermost shell.","Na becomes Na⁺ by LOSING its single outer electron; chlorine gains one.","Gain vs lose swapped.","medium"),
(12,6,"T","Cleavage is the tendency of a mineral to break along weak planes.","Planes of weak bonding.","",""),
(13,7,"T","The greater the water content of a rock, the lower its melting point.","Water lowers melting temperature (flux melting at subduction zones).","",""),
(14,8,"T","A magma's viscosity is affected by its composition, temperature and dissolved gases.","Silica ↑ viscosity; temperature ↑ lowers it; dissolved gas lowers it.","",""),
(15,7,"T","Igneous rocks that form at depth are intrusive or plutonic.","Plutonic = intrusive.","",""),
(16,7,"T","In an aphanitic igneous rock, the mineral grains are not visible to the unaided eye.","Aphanitic = fine-grained (fast cooling).","",""),
(17,6,"T","Specific gravity compares the weight of a mineral to the weight of an equal volume of water.","Definition of specific gravity.","",""),
(18,7,"T","Coarse-grained igneous rocks form because they cooled very slowly.","Slow cooling at depth → large crystals.","",""),
(19,8,"T","Water vapour, carbon dioxide and sulfur dioxide are the most common gases in magma.","H₂O, CO₂, SO₂ are the main volcanic gases.","",""),
(20,8,"F","Composite volcanoes have low slopes because they are made of fluid basaltic lava flows.","That describes SHIELD volcanoes. Composite cones are steep, andesitic, alternating lava + pyroclastics.","Shield ↔ composite swap.",""),
(21,1,"T","The solar system consists of the Sun and 8 planets.","8 planets since Pluto's 2006 reclassification.","Compare T/F 50 (9 planets = F).",""),
(22,1,"T","Photosynthesis is the process through which cyanobacteria purified the early poisonous atmosphere.","Cyanobacteria released O₂, transforming the early CO₂-rich atmosphere.","","medium"),
(23,1,"F","Centrifugal force pulls planets towards the Sun but gravitational force pulls them away.","Reversed: gravity pulls toward the Sun; 'centrifugal' tendency is outward.","Forces swapped.",""),
(24,12,"T","A fossil that was widespread geographically but limited to a short time span is an index fossil.","Definition of an index (guide) fossil.","",""),
(25,4,"T","Folds with a horizontal fold axis are known as non-plunging folds.","Horizontal hinge line = non-plunging.","Source misspelled 'non-plugging'.","medium"),
(26,4,"F","The difference between an inclined fold and an overturned fold is the interlimb angle.","They differ in the dip of the axial plane and limbs (overturned: one limb rotated past vertical). Interlimb angle measures tightness (open/tight/isoclinal).","","medium"),
(27,4,"T","The block above the fault plane is the hanging wall.","Hanging wall above, footwall below.","",""),
(28,4,"T","An elevated block bounded by extensional (normal) faults is a horst.","Horst = uplifted; graben = down-dropped.","",""),
(29,5,"F","Surface waves are the slowest and arrive before secondary waves.","Slowest is right, but they arrive AFTER P and S.","",""),
(30,5,"F","The P-wave shadow zone ranges between 103° and 180°.","P shadow ≈ 103°–143° (P reappears beyond); 103°–180° is the S-wave shadow zone.","P vs S shadow.",""),
(31,5,"T","Earthquakes occur mostly along plate boundaries (subduction zones, mid-ocean ridges, transform faults).","Most seismicity is at plate boundaries.","",""),
(32,8,"F","Pahoehoe lava flows move very slowly at 5–50 m/hr and are ropy.","Ropy = pahoehoe (correct), but pahoehoe is the more fluid, faster flow; the 5–50 m/hr figure describes slow aa flows.","Mixed facts.","medium"),
(33,8,"T","The three main products of volcanoes are lava, gases and pyroclastic materials.","Lava flows, gases, pyroclastics.","",""),
(34,6,"T","A mineral is a naturally occurring, generally inorganic crystalline solid with definite composition and ordered atomic arrangement.","Definition of a mineral.","",""),
(35,6,"T","Only 8 elements account for ~98–99% of the Earth's crust.","O, Si, Al, Fe, Ca, Na, K, Mg ≈ 98.5%.","","low"),
(36,6,"F","Silicon and carbon account for almost 75% of Earth's crust.","Oxygen (~46.6%) + silicon (~27.7%) ≈ 75%.","Carbon ↔ oxygen.",""),
(37,6,"F","Most economic minerals are silicate minerals.","Rock-forming minerals are mostly silicates; most ores/economic minerals are non-silicates (oxides, sulfides, carbonates…).","","medium"),
(38,2,"T","On average, plate area created each year equals plate area destroyed.","Earth's size is constant: creation at ridges ≈ destruction at subduction zones.","",""),
(39,2,"F","The Eurasian plate contains Europe and all parts of Asia.","India and Arabia lie on separate plates.","",""),
(40,2,"T","The Pacific plate is the largest and fastest-moving plate.","Largest plate and among the fastest.","","medium"),
(41,2,"F","Trenches are found at both convergent and divergent boundaries.","Trenches form only where subduction occurs (convergent).","",""),
(42,2,"F","The base of the continental shelf marks the ocean–continent boundary.","The true boundary lies at the continental slope / its base, beyond the shelf.","","medium"),
(43,12,"F","A rock is older than the rock it cuts.","Cross-cutting: the cutting feature is YOUNGER.","",""),
(44,5,"F","During an earthquake, energy is released from the epicentre.","Energy is released at the focus (hypocentre); the epicentre is the surface point above it.","Focus vs epicentre.",""),
(45,5,"F","L-waves travel through the body of the Earth.","L (Love) and Rayleigh waves are surface waves.","",""),
(46,2,"T","The Atlantic Ocean is opening due to sea-floor spreading.","Mid-Atlantic Ridge spreading.","",""),
(47,4,"T","Rifting is associated with extensional (normal) faults.","Rifts form under tension.","",""),
(48,3,"F","Continental crust is thicker and denser than oceanic crust.","Thicker yes, but LESS dense (~2.7 vs ~3.0 g/cm³).","Half-true statement.",""),
(49,1,"F","The Earth is about 4.7 billion years old.","Accepted age ≈ 4.54–4.6 billion years.","","medium"),
(50,1,"F","The solar system consists of the Sun and 9 planets.","8 planets.","",""),
(52,1,"T","Centrifugal forces pull planets away from the Sun but strong gravity keeps them attracted to it.","Correct balance (compare T/F 23).","",""),
(54,1,"F","Terrestrial (inner) planets are larger than Jovian (outer) planets.","Jovian planets are much larger.","",""),
(55,3,"T","The inner core is solid; the outer core is liquid.","Inner core solid (pressure); outer core liquid (S-waves stop).","",""),
(56,9,"F","Permeability of a rock is inversely related to its porosity.","Generally permeability increases with connected porosity.","Source line corrupted by handwriting.","low"),
(57,6,"T","Quartz is one of the most competent and stable minerals.","Hard (7), no cleavage, chemically resistant.","",""),
(58,9,"T","Clay minerals may pose problems for engineering foundations.","Clays swell/shrink and lose strength when wet.","","medium"),
(59,7,"F","In Bowen's reaction series, olivine, pyroxene and Ca-plagioclase are among the last minerals to crystallize.","They crystallize FIRST (high temperature); quartz, K-feldspar, muscovite are last.","First ↔ last.",""),
(60,3,"T","Earth's interior shows a gradual increase in temperature and density with depth.","Both increase with depth (with jumps at boundaries).","",""),
(61,12,"F","A geologic time scale indicates relative age rather than absolute age.","The time scale was built by relative dating but now carries numerical (absolute) ages too.","Disputed wording — confirm with course slides.","low"),
(62,3,"T","The rock cycle describes how rocks are transformed and recycled.","","",""),
(63,10,"T","Phyllite is a metamorphic rock.","Low–medium grade, between slate and schist.","",""),
(64,5,"F","S-waves travel faster than P-waves.","P (primary) is fastest.","",""),
(65,2,"T","The Red Sea is an example of a divergent boundary.","Young ocean between Africa and Arabia.","",""),
(66,2,"F","Since oceanic crust is continually produced, Earth's size is increasing.","Production is balanced by subduction.","",""),
(67,2,"F","Pangaea started to split about 100 million years ago.","Break-up began ~200 million years ago.","",""),
(68,2,"T","The Atlantic opened by divergence of South America away from Africa.","","",""),
(69,2,"T","Alfred Wegener proposed continental drift.","1915.","",""),
(70,2,"T","The Hawaiian Islands formed on top of a hot spot.","Intraplate hot spot under the Pacific plate.","",""),
(71,5,"T","An M6 earthquake releases about 32 times more energy than an M5.","Each magnitude step ≈ 32× energy (10× amplitude).","Amplitude (10×) vs energy (32×).",""),
(72,2,"T","Transform boundaries are places where shear stresses dominate.","Plates slide past each other.","",""),
(73,5,"T","A station at 140° is in the S-wave shadow zone; both P and S direct waves will not be recorded.","140° lies inside the P shadow (103°–143°) and the S shadow (>103°).","","medium"),
(74,9,"F","Carbonate rocks are detrital in origin.","Carbonates are chemical/biochemical.","",""),
(75,10,"T","Gneiss is a high-grade metamorphic rock.","","",""),
(76,10,"F","Contact metamorphism occurs under high pressure conditions.","Contact = high temperature, low pressure.","",""),
(77,9,"T","Chemical sediments originate from material carried in solution to lakes and seas.","","",""),
(78,5,"F","Most earthquakes are located away from plate boundaries.","Most are at boundaries.","",""),
(79,10,"F","Quartzite is an example of a foliated metamorphic rock.","Quartzite is non-foliated.","",""),
(80,10,"T","Metamorphism of limestone forms marble.","","",""),
(81,9,"F","Rock salt is biochemical in origin.","Rock salt (halite) is an inorganic chemical evaporite.","",""),
(82,2,"T","Old oceanic crust is destroyed along subduction zones.","","",""),
(83,2,"F","Panthalassa is a supercontinent that broke apart 200 million years ago.","Panthalassa was the ocean surrounding the supercontinent Pangaea.","Ocean vs continent.",""),
(84,6,"T","The streak of hematite is red(-brown); the streak of magnetite is black.","","",""),
(86,9,"T","Rock salt forms by inorganic (chemical) processes.","Halite precipitates inorganically from evaporating water. (Source wording 'mineral formed from an inorganic force' is garbled.)","","low"),
(87,2,"F","Along subduction zones lithosphere is created, balanced by destruction at divergent boundaries.","Reversed: created at divergent, destroyed at subduction zones.","",""),
(88,8,"F","An active aa lava flow advances more rapidly than an active pahoehoe flow.","Pahoehoe (more fluid) usually advances faster than aa.","Source line partly garbled.","low"),
(89,14,"T","The Arabian Plate lies opposite (colliding with) the Zagros collision zone.","Arabia converges with Eurasia along the Zagros fold-thrust belt.","Wording unusual.","medium"),
(91,8,"T","Shield volcanoes are the largest in size compared with other types of volcanoes.","e.g., Mauna Loa.","",""),
(92,5,"T","Rayleigh-wave particle motion is elliptical and retrograde (opposite to propagation at the top).","","","medium"),
(93,8,"F","Basaltic lava is more viscous than andesitic lava.","Basalt (low silica) is LESS viscous.","",""),
(94,5,"F","S-waves can propagate in the outer core and mantle.","S-waves cannot pass through the liquid outer core.","",""),
(95,5,"T","Gravimeters measure the vertical component of the gravity field.","","","medium"),
(96,5,"T","Magnetometers measure horizontal, vertical and total magnetic fields.","","","medium"),
(97,5,"T","Magnetic poles are both repulsive and attractive.","Like poles repel, unlike attract.","",""),
(98,3,"T","The lithosphere has brittle behaviour.","Rigid, brittle outer shell.","",""),
(99,3,"F","The mantle is heavier (denser) than the core.","The core is densest.","",""),
(100,7,"T","Magma can be created in areas of low lithospheric pressure.","Decompression melting (ridges, hot spots).","",""),
(101,8,"T","Stratovolcanoes are built by many repeated eruptions.","Alternating lava and pyroclastic layers.","",""),
(102,6,"F","The silicon tetrahedron is the fundamental building block of all minerals.","Only of SILICATE minerals.","'all' is the trap.",""),
(103,6,"T","Plagioclase can be sodium-rich and calcium-rich.","Solid solution albite (Na) → anorthite (Ca).","",""),
]
for n,t,a,q,why,trap,conf in TF:
    add(f"A-T{n:03d}",t,"tf",q,a,why,f"A T/F {n}",trap=trap,conf=conf or "high",
        flags=("Source text partly corrupted by handwriting." if conf=="low" else ""))
for n,orig in {51:22,53:24,85:13,90:11}.items():
    o=[x for x in Q if x["id"]==f"A-T{orig:03d}"][0]
    add(f"A-T{n:03d}",o["topic"],"tf",o["q"],o["answer"],f"See A-T{orig:03d}.",f"A T/F {n}",dup=f"A-T{orig:03d}",conf=o["conf"])

# ---------------- Source A — Fill in the blanks ----------------
FB = [
(1,1,"The Sun is a ______, made up mainly of hydrogen and helium.","star","",""),
(2,1,"The currently accepted age of Earth is ______.","about 4.54–4.6 billion years","",""),
(3,6,"A measure of the resistance of a mineral to abrasion or scratching is ______.","hardness","",""),
(4,6,"The mineral that reacts with hydrochloric acid producing bubbles of CO₂ is ______.","calcite","",""),
(5,7,"Basalt is the aphanitic (fine-grained) equivalent of ______.","gabbro","",""),
(6,7,"A porphyritic texture has phenocrysts and the ______.","groundmass","",""),
(7,8,"The ______ volcano is a large, nearly symmetrical structure of lava and pyroclastic material.","composite (stratovolcano)","",""),
(8,8,"The average composition of a large composite cone is similar to ______.","andesite","",""),
(9,2,"The Himalaya formed by collision of the ______ plate and the ______ plate.","Indian; Eurasian","",""),
(10,5,"Earthquakes are most commonly associated with ______.","plate boundaries","",""),
(11,2,"The largest tectonic plate is the ______.","Pacific plate","",""),
(12,5,"The energy released by a magnitude 4 earthquake is ______ times greater than a magnitude 5.","Statement is reversed: an M5 releases ≈32× MORE energy than an M4 (M4 = 1/32 of M5).","","low"),
(13,5,"The P-wave shadow zone is located between ______.","about 103° and 143° from the epicentre","Some texts round to 140°.",""),
(14,1,"The process that separated Earth into core, mantle and crust is ______.","(chemical/density) differentiation","",""),
(15,1,"The hypothesis proposed for the formation of the solar system is the ______.","nebular hypothesis","",""),
(16,1,"The paths along which planets revolve are called ______.","orbits","",""),
(18,10,"Slate is a ______ metamorphic rock.","foliated (low-grade)","",""),
(19,2,"The driving mechanism for plate movement is mantle ______ currents.","convection","Course slides name mantle convection as the main driving force.",""),
(20,5,"The point of first energy release is the ______; the point above it on the surface is the ______.","focus (hypocentre); epicentre","",""),
(21,5,"______ waves shake rocks at right angles to the direction of travel.","S (secondary/shear)","",""),
(22,10,"Hornfels forms during ______ metamorphism.","contact","",""),
(23,9,"Gypsum is an example of ______ sedimentary rocks.","chemical (evaporite)","",""),
(24,3,"Going from the surface to the interior, density and temperature ______.","increase","",""),
(25,2,"New oceanic crust forms at ______.","mid-ocean ridges","",""),
(26,2,"Early rift: East African Rift; young ocean: ______; mature ocean: ______.","Red Sea; Atlantic Ocean","",""),
(27,5,"The Richter scale is based on the ______ of the largest seismic wave on a seismogram.","amplitude","",""),
(28,2,"The San Andreas fault is an example of a ______ fault.","transform","",""),
(29,9,"A sedimentary rock of rounded particles > 4 mm is ______.","conglomerate","Wentworth gravel starts at > 2 mm; source uses 4 mm.","medium"),
(30,9,"The property of sediments describing similarity of grain sizes is ______.","sorting","",""),
(31,5,"Magnetic susceptibility of air is ______.","approximately zero","",""),
(32,5,"Density of air is ______.","≈ 1.2 kg/m³ (≈ 0.0012 g/cm³)","","medium"),
(33,5,"Magnetic permeability of air is ______.","≈ that of free space (relative permeability ≈ 1)","","medium"),
(34,5,"The difference in gravity between equator and poles is ______.","≈ 5 Gal (≈ 0.5%; ~978 vs ~983 Gal)","","medium"),
(35,5,"The difference of the horizontal magnetic field between equator and poles is ______.","large — maximum at the magnetic equator, zero at the poles","","medium"),
(36,5,"The average Bouguer anomaly on land near sea level is almost ______.","zero","","medium"),
(37,5,"The value of g at the centre of the Earth is ______.","zero","Not 'maximum'.",""),
(38,5,"Weight of an object on the surface of a geoid is ______.","UNCERTAIN — source answer illegible; geoid is an equipotential surface but g (and weight) still varies with latitude.","","low"),
(39,5,"Declination varies from ______.","0° to 360° (or −180° to +180°)","","medium"),
(40,5,"Magnetic inclination varies from ______.","−90° to +90°","",""),
(41,10,"______ are large crystals in a matrix of small crystals in metamorphic rocks.","porphyroblasts","",""),
(42,9,"A sedimentary rock of rounded particles < 4 mm is ______.","sandstone","Sand = 1/16–2 mm in the Wentworth scale.","medium"),
]
for n,t,q,a,trap,conf in FB:
    add(f"A-F{n:02d}",t,"fill",q,a,"",f"A Fill {n}",trap=trap,conf=conf or "high",
        flags=("Source statement is scientifically reversed." if n==12 else "Answer illegible in source." if n==38 else ""))
add("A-F17",2,"fill","The largest lithospheric plate is ______.","Pacific plate","See A-F11.","A Fill 17",dup="A-F11")

# ---------------- Source B ----------------
B = [
("B-02",9,"mcq","Clastic (detrital) sedimentary rocks are classified primarily by","d","Detrital rocks are named by grain size (gravel → conglomerate/breccia, sand → sandstone, mud → shale).",["Mineral composition","Angularity","Sorting","Grain size"],"Chemical rocks are classified by composition.","","high"),
("B-03",5,"mcq","Deep-earthquake focuses occur at","b","Deep foci occur in subducting slabs at convergent boundaries.",["Divergent","Convergent","Transform","Continental rifting"],"","","high"),
("B-04",13,"mcq","What happens to atomic number and mass number during electron capture?","b","A proton captures an electron and becomes a neutron: atomic number −1, mass number unchanged.",["Atomic number +1, mass unchanged","Atomic number −1, mass number unchanged","Atomic number same, mass +1","Atomic number −1, mass +1"],"Beta emission: atomic number +1.","Option B text truncated in source; completed from handwritten note 'remains unchanged'.","medium"),
("B-05",3,"tf","Basalt rock is a component of oceanic crust.","T","Oceanic crust = basalt (top) + gabbro (below).",[],"","","high"),
("B-06",7,"tf","Gabbro is to basalt, as granite is to rhyolite.","T","Intrusive : extrusive equivalents of the same composition.",[],"","","high"),
("B-07",8,"tf","Felsic eruptions are comparatively less explosive and fast flowing.","F","Felsic magma is viscous and gas-rich → MORE explosive and slow-flowing.",[],"","","high"),
("B-08",12,"mcq","Which is used to determine relative ages in a rock sequence?","d","Stratigraphy (superposition), fossils (faunal succession) and cross-cutting relationships are all relative-dating tools.",["Stratigraphy","Fossils","Cross-cutting relationship","All of these"],"","","high"),
("B-09",2,"tf","Mid-ocean ridges are places where old oceanic crust is destroyed.","F","New crust is CREATED at ridges; old crust is destroyed at subduction zones.",[],"","","high"),
("B-14",13,"mcq","Half-life 500 years; 6.25% of the original parent remains. Estimate the age.","d","6.25% = (1/2)⁴ → 4 half-lives × 500 = 2000 years.",["500 years","1000 years","1500 years","2000 years"],"","Referenced chart is missing; solvable without it.","high"),
("B-15",13,"mcq","Approximately how much parent isotope remains after 3.5 half-lives?","d","(1/2)^3.5 ≈ 0.088 → ≈ 9%; closest option 8%.",["16%","12%","4%","8%"],"","Referenced chart is missing; answer computed.","medium"),
("B-16",1,"mcq","The principle of ______ states that the present is the key to the past.","d","Uniformitarianism (Hutton).",["Original horizontality","Superposition","Faunal succession","Uniformitarianism"],"","","high"),
("B-17",13,"mcq","Parent and daughter are each 50% of the total. How many half-lives have passed?","b","After 1 half-life P = D = 50% (D/P = 1).",["0","1","2","3"],"","","high"),
("B-18",12,"mcq","The principle of superposition states that","a","Younger strata overlie older strata (undisturbed sequence).",["Younger strata overlie older strata","An igneous intrusion is always younger than surrounding rock","The present is the key to the past","Sediments are deposited horizontally"],"b = cross-cutting; c = uniformitarianism; d = original horizontality.","","high"),
("B-19",12,"mcq","If an igneous dike cuts across a sequence of sedimentary beds,","b","Cross-cutting: the beds must be older than the dike.",["The dike must be older","The beds must be older","They formed at the same time","Cannot be determined"],"","","high"),
("B-21",8,"mcq","A volcanic neck is created","c","The solidified conduit is exposed when erosion removes the softer cone.",["During volcanic activity","After volcanic activity and sedimentation","After volcanic activity and erosion","All answers are correct"],"","","high"),
("B-22",5,"mcq","Body waves are seismic waves that","c","P and S spread out from the focus in all directions through Earth's interior.",["Cause most damage","Are the last to arrive","Spread out from the focus in all directions"],"Surface waves cause most damage and arrive last.","","high"),
("B-23",2,"mcq","Plate tectonics helps explain where and why there are ______ on Earth.","e","Earthquakes, volcanoes, mountain belts, ridges and trenches all follow plate boundaries.",["Earthquakes","Volcanoes","Mountain belts","Oceanic ridges and trenches","All of the answers are correct"],"","","high"),
("B-24",5,"mcq","The Richter scale measures","d","Based on the largest amplitude recorded on a seismogram.",["The smallest amplitude","The largest fault displacement","The energy released in the fault","The largest amplitude of seismic wave"],"Moment magnitude relates to energy/fault slip.","","high"),
("B-25",10,"tf","Chlorite and zeolite are associated with low-grade metamorphism, whereas staurolite indexes intermediate grades.","T","Index minerals: chlorite (low) → biotite → garnet → staurolite (intermediate) → kyanite → sillimanite (high).",[],"","","high"),
("B-26",2,"mcq","Which of the following indicates direction of plate motion?","a","Magnetic-anomaly stripes are symmetric about the ridge and record spreading direction/rate (perpendicular to the stripes).",["Trend of magnetic reversal patterns","Depth of the subducting slab","Trend of oceanic trenches"],"Hot-spot tracks and transform faults also record motion direction.","","medium"),
("B-27",7,"mcq","Which extrusive–intrusive pair has the same mineral composition?","c","Basalt (extrusive) = gabbro (intrusive), both mafic.",["Andesite and granite","Basalt and diorite","Basalt and gabbro","Granite and gabbro"],"","","high"),
("B-28",8,"mcq","Which of the following does NOT decrease magma viscosity?","c","More silica INCREASES viscosity; water, gas and higher temperature decrease it.",["Water","Gas","Silica","Temperature"],"","","high"),
("B-29",10,"mcq","Which best describes metasomatism?","c","Chemical change of a rock by hydrothermal fluids (ions added/removed).",["Melting of rocks","Mechanical breakdown","Chemical alteration by hydrothermal fluids","Recrystallization without chemical change"],"","","high"),
("B-30",4,"multi","Factors that affect how rocks deform (more than one answer):","A,B,C,D","Temperature, confining pressure, rock type (composition) and time all control brittle vs ductile behaviour.",["Temperature","Confining pressure","The type of rock","Time"],"","","high"),
("B-31",14,"mcq","The Hajar Super-group is composed mainly of ______ and formed ______.","a","Hajar Supergroup = shallow-marine carbonate platform deposited on the Arabian passive margin during the opening of the (Neo-)Tethys Ocean (Permian–Cretaceous).",["Carbonate, during the opening of the Tethys Ocean","Carbonates, formed in the deep ocean","Carbonate, before the opening of the Tethys","Carbonate, during super-sequence B","Carbonate, after obduction of the B super-group"],"","No Topic 14 slides available — verify against course slides.","medium"),
("B-32",4,"mcq","All of the following are related to folds EXCEPT","d","Displacement (slip) describes faults.",["Angle of plunge","Axial plane","Limb","Displacement","Antiform"],"","","high"),
]
for id,t,typ,q,a,why,opts,trap,flags,conf in B:
    add(id,t,typ,q,a,why,f"B Q{id[2:].lstrip('0')}",options=opts,trap=trap,flags=flags,conf=conf)

out = pathlib.Path(__file__).with_name("questions.json")
out.write_text(json.dumps(Q, ensure_ascii=False, indent=1), encoding="utf-8")
uniq = [q for q in Q if not q["dup_of"]]
print(f"{len(Q)} items ({len(uniq)} unique, {len(Q)-len(uniq)} duplicates) -> {out}")
