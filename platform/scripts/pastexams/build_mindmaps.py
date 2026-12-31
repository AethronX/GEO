# 13 — One landscape mind map per topic, ordered by final-exam priority. Content = the bank's recurring answers only.
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_pack as bp
from build_revision import TP, ORDER, LVL
from build_pack import TAR, TN, pct, fin_t, FIN_TOT

# topic: (hook, [(branch title, is_red, [facts])], [traps])
M = {
1: ('Nebula → Accretion → Differentiation → 4.6 b.y.', [
  ('Planets', 1, ['<b>Terrestrial (inner)</b>: Mercury, Venus, Earth, Mars → small, rocky, <b>DENSE</b>', '<b>Jovian (outer)</b>: Jupiter, Saturn, Uranus, Neptune → large, gaseous, low density', '8 planets · Pluto is NOT a planet']),
  ('Nebular hypothesis', 0, ['Rotating cloud of gas & dust = <b>solar nebula</b>', 'Sun = a <b>star</b> made of <b>H + He</b>', 'All planets formed at about the same time']),
  ('Early Earth', 0, ['Age = <b>4.6 billion years</b> (4.7 = F)', 'Heating: impacts of planetesimals, gravitational compression, radioactive decay · volcanic eruption is NOT a cause', '<b>Accretion</b> = growth · <b>Differentiation</b> = Fe & Ni sink → core']),
  ('Atmosphere & spheres', 0, ['O₂ came from <b>cyanobacteria</b> (photosynthesis)', 'Oceans hold ≈ <b>97%</b> of Earth\'s water', 'Atmosphere · hydrosphere · biosphere · geosphere']),
  ('Ideas in geology', 0, ['<b>Uniformitarianism</b> (Hutton): the present is the key to the past', '<b>Catastrophism</b>: sudden worldwide catastrophes', 'Sedimentary rocks form at Earth\'s surface'])],
 ['heavier ≠ denser: Jupiter is heavier, Earth is denser', 'accretion (growth) ≠ differentiation (layering)']),
2: ('Divergent CREATES · Convergent DESTROYS · Transform SLIDES', [
  ('Divergent', 1, ['Plates move apart → <b>new oceanic crust</b> = <b>sea-floor spreading</b>', 'Mid-ocean ridge (Mid-Atlantic) · rift zones · <b>Red Sea</b> = young ocean', 'New basaltic ocean · hydrothermal solutions · shallow quakes']),
  ('Convergent', 1, ['Crust destroyed at <b>subduction zones</b> (trenches)', 'Ocean–continent: <b>Andes</b> (Peru–Chile trench) · Ocean–ocean: the <b>older, denser</b> plate sinks → island arc', 'Continent–continent: <b>Himalaya</b> (India + Eurasia), <b>Zagros</b> (Arabia + Eurasia) · suture = collided & welded']),
  ('Transform', 0, ['Plates slide past = conservative (no crust made or lost)', '<b>San Andreas</b> Fault', 'Transform faults run <b>perpendicular</b> to ridge segments (parallel = F)']),
  ('Hot spots', 1, ['Mantle plume <b>inside</b> a plate (intraplate) → <b>Hawaii</b>', 'Island chain gets older away from the hot spot', '→ shows the <b>direction of plate motion</b>']),
  ('Evidence', 0, ['Drift: fit of continents, fossils (<b>Mesosaurus</b>, Glossopteris), matching rocks & mountain belts', 'Spreading: magnetic stripes; sea floor <b>oldest farthest</b> from the ridge', 'Deep Sea / Ocean Drilling Project']),
  ('Numbers & facts', 1, ['<b>Pacific</b> = largest plate', 'Pangaea broke up ≈ <b>200 Ma</b> · Earth\'s size is constant (crust made = crust destroyed)', 'Deep-focus quakes (>300 km) only at subduction zones', 'Passive margins (W Africa, E USA) = NO subduction']),
  ('Calculation', 1, ['distance (m) = years × rate (in/yr) × 2.54 ÷ 100', '85 yr × 2 in/yr = 170 in = 431.8 cm ≈ <b>4.3 m</b>'])],
 ['ocean–ocean: the OLDER plate subducts, not the younger', 'Red Sea = divergent · Himalaya = convergent · San Andreas = transform']),
3: ('Rock cycle arrows + rigid litho on weak astheno', [
  ('Rock cycle', 1, ['Igneous → <b>uplift, weathering & erosion, transport, deposition</b> → sediments', 'Sediments → <b>burial, compaction & cementation</b> (lithification) → sedimentary', 'Sedimentary → <b>heat & pressure</b> → metamorphic → <b>melting</b> → magma → <b>cooling & crystallization</b> → igneous']),
  ('Crust', 1, ['<b>Continental</b>: 40–70 km, granitic, thicker but LESS dense', '<b>Oceanic</b>: ≈ 7 km, basaltic, denser', 'Oceanic crust is NOT enriched in K, Na, Si']),
  ('Layers', 1, ['<b>Lithosphere</b> = crust + uppermost mantle, rigid plates', '<b>Asthenosphere</b> = weak upper mantle (100–250 km) → <b>permits plate motion</b>', '<b>Moho</b> = boundary crust / mantle']),
  ('Core', 0, ['Made of <b>iron + nickel</b>', 'Outer core liquid (S-waves stop) · inner core solid', 'Interior known from <b>seismic wave travel times</b>']),
  ('With depth', 0, ['Temperature, pressure and density all <b>increase</b>', 'Geothermal gradient = rise of temperature with depth', 'Continental margin: shelf → slope → <b>rise</b>'])],
 ['continental crust is thicker but LESS dense than oceanic', 'Moho = crust/mantle (not mantle/core)']),
4: ('Tension pulls DOWN (normal) · Compression pushes UP (reverse)', [
  ('Dip-slip faults', 1, ['<b>Normal</b>: hanging wall DOWN · tension · divergent · graben & horst', '<b>Reverse</b>: hanging wall UP · compression · convergent', '<b>Thrust</b> = low-angle (&lt;45°) reverse → older rocks over younger · <b>listric</b> = curved normal']),
  ('Strike-slip', 0, ['Horizontal movement · transform boundary', '<b>Right-lateral (dextral)</b> / left-lateral (sinistral)', 'Stand on either block: the other block moved right = dextral']),
  ('Anticline / syncline', 1, ['<b>Anticline</b> = arch, <b>oldest</b> rocks in the core', '<b>Syncline</b> = trough, <b>youngest</b> rocks in the core', 'Parts: limbs · hinge · axial plane · inflection points']),
  ('Fold types', 0, ['By axial plane: upright · inclined · <b>overturned</b> (both limbs dip the same way) · recumbent', 'By interlimb angle: open · tight · isoclinal', 'Horizontal fold axis = non-plunging · tilted axis = plunging']),
  ('Measure', 1, ['<b>Wavelength</b> = crest → crest', '<b>Amplitude</b> = ½ the crest-to-trough height', 'Strike ⟂ dip direction']),
  ('Stress & strain', 0, ['Caused by <b>tectonic forces</b>: tension, compression, shear', 'Controls: temperature, confining pressure, time, rock type', 'Deep (high pressure): grains flatten & elongate'])],
 ['amplitude is HALF the height, not the full height', 'overturned ≠ recumbent (horizontal axial plane)']),
5: ('P = Primary/Push · S = Secondary/Shake/Solid-only', [
  ('Where', 1, ['<b>Focus</b> (hypocenter) = where rupture starts, inside Earth', '<b>Epicenter</b> = point on the surface above the focus', 'Locate: <b>S–P delay</b> at 3 stations → triangulation']),
  ('Waves', 1, ['<b>P</b>: compressional, parallel to travel, fastest, solids + liquids', '<b>S</b>: shear, perpendicular, solids only', '<b>Surface</b> (L) waves: slowest, arrive LAST, most damage']),
  ('Size', 1, ['<b>Magnitude</b> (Richter): energy, one number, <b>logarithmic</b> · +1 = 10× amplitude ≈ <b>32× energy</b>', '<b>Intensity</b> (Mercalli): damage, changes from place to place', 'Nomogram: 100 km & 1 mm ≈ M 3']),
  ('Inside Earth', 1, ['S stops at <b>2900 km</b> → outer core LIQUID', 'P speeds up at <b>5150 km</b> → inner core SOLID', 'Shadow zone: P <b>103°–142°</b> · S 103°–180° · LVZ = asthenosphere']),
  ('Where they happen', 0, ['Mostly along <b>plate boundaries</b>', 'Deep-focus quakes only at subduction zones', 'Quake under the ocean → <b>tsunami</b>']),
  ('Tools & math', 0, ['Seismo<b>graph</b> = instrument · seismo<b>gram</b> = record', 'Bigger S–P time → farther epicenter', 'distance = Δt ÷ (1/Vs − 1/Vp)'])],
 ['surface waves arrive AFTER S waves', 'magnitude ≠ intensity · seismograph ≠ seismogram']),
6: ('Mohs: Tall Girls Can Flirt And Other Queer Things Can Do', [
  ('Mineral =', 1, ['<b>Naturally occurring</b>, <b>inorganic</b>, <b>solid</b>', 'Definite chemical composition', 'Ordered crystal structure']),
  ('Formulas', 1, ['<b>Calcite CaCO₃</b>: fizzes in HCl', 'Dolomite CaMg(CO₃)₂ · olivine (Mg,Fe)₂SiO₄ → both contain Mg', 'Gypsum = calcium sulfate + water · CO₃ carbonate ≠ SO₄ sulfate']),
  ('Properties', 1, ['<b>Hardness</b> = resistance to scratching (Mohs)', '<b>Cleavage</b> = breaking along planes of weak bonds', 'Fracture · luster · streak · colour']),
  ('Mohs 1 → 10', 0, ['Talc · Gypsum · Calcite · Fluorite · Apatite', 'Orthoclase · Quartz · Topaz · Corundum · Diamond', 'Fingernail ≈ 2.5 · glass ≈ 5.5']),
  ('Silicates', 0, ['SiO₄ tetrahedron = <b>1 Si + 4 O</b> · Si is smaller than O', 'Dark (ferromagnesian): olivine, pyroxene, hornblende, biotite', 'Light: quartz, muscovite, orthoclase']),
  ('Bonds', 0, ['<b>Ionic</b> = electrons transferred', '<b>Covalent</b> = electrons shared'])],
 ['the fingernail scratches only talc and gypsum', 'carbonate (CO₃) ≠ sulfate (SO₄)']),
7: ('More silica → more viscous → more explosive', [
  ('Magma table', 1, ['<b>45–55%</b> basaltic (mafic) → basalt / gabbro', '<b>55–65%</b> andesitic (intermediate) → andesite / diorite', '<b>&gt;65%</b> rhyolitic / granitic (felsic) → rhyolite / granite']),
  ('Textures', 1, ['<b>Aphanitic</b>: crystals too small to see, fast cooling (volcanic)', '<b>Phaneritic</b>: visible crystals, slow cooling (granite, gabbro)', '<b>Porphyritic</b>: two crystal sizes = <b>two-stage cooling</b>']),
  ('Viscosity', 0, ['<b>Silica ↑ → viscosity ↑</b>', 'Rhyolite &gt; andesite &gt; basalt', 'Viscous magma → explosive eruption']),
  ('Bowen\'s series', 0, ['First (hot): <b>olivine</b> + <b>Ca-plagioclase</b>', 'Last (cool): K-feldspar, muscovite, <b>quartz</b>', 'First to crystallize = first to weather']),
  ('Intrusions', 0, ['<b>Batholith</b> = largest · laccolith = second (exam options)', '<b>Dike</b> = cuts across layers (discordant)', '<b>Sill</b> = parallel to layers (concordant)']),
  ('Which rock has most…', 0, ['Most quartz: <b>granite</b>', 'Basalt / gabbro = Ca-plagioclase + pyroxene (augite) ± olivine'])],
 ['porphyritic = two-stage cooling, not one', 'dike cuts across, sill runs parallel']),
8: ('Shield = runny basalt · Strato = sticky andesite', [
  ('Volcano types', 1, ['<b>Shield</b>: low-viscosity basaltic lava, gentle slopes, <b>Hawaii / Mauna Loa</b>', '<b>Stratovolcano</b> (composite): viscous andesitic magma, explosive', 'Cinder cone: small, steep']),
  ('Where', 0, ['Divergent ridges · subduction zones (Andes)', '<b>Hot spots</b> inside plates (Hawaii)', 'Flood basalts · fissure eruptions']),
  ('Lava', 0, ['<b>Pahoehoe</b> = smooth, ropy', '<b>Aa</b> = rough, blocky', 'Pillow lava = erupted under water']),
  ('Craters', 0, ['<b>Crater</b> &lt; 1 km', '<b>Caldera</b> &gt; 1 km, formed by <b>collapse</b>', 'Pyroclastics = fragments thrown out'])],
 ['aa lava is not listed → choose "None of the above"', 'Mauna Loa = shield, not strato']),
9: ('Size decides the name: Gravel · Sand · Silt · Clay', [
  ('Grain-size table', 1, ['<b>2–256 mm</b> gravel → conglomerate (rounded) / breccia (angular)', '<b>1/16–2 mm</b> sand → sandstone', '<b>0.004–0.062 mm</b> silt → siltstone · <b>&lt;0.004</b> clay → shale']),
  ('Rock groups', 0, ['<b>Clastic (detrital)</b> = physically deposited particles', '<b>Chemical</b> = precipitated from water (evaporites)', '<b>Biochemical</b> = from shells (limestone)']),
  ('Evaporites', 0, ['Gypsum, halite', 'Form in <b>sabkha</b> and dry lakes (playa)', 'NOT in wind-blown (aeolian) dunes']),
  ('Processes', 1, ['<b>Lithification = compaction + cementation</b>', 'Smaller pieces → MORE surface area → <b>faster</b> weathering']),
  ('Texture words', 1, ['<b>Sorting</b> = how similar the grain sizes are', 'Rounding = how smooth the edges are', 'Sphericity = how close to a sphere'])],
 ['sorting ≠ rounding ≠ sphericity', 'conglomerate (rounded) vs breccia (angular)']),
10: ('Some People Should Graduate: Slate → Phyllite → Schist → Gneiss', [
  ('Agents', 1, ['Heat · confining pressure · differential stress · chemically active fluids', 'All four can act <b>together</b> · erosion is NOT an agent', 'Rock stays <b>solid</b>: minerals & texture change, maybe chemistry']),
  ('Contact metamorphism', 1, ['Heat next to an intrusion → aureole', 'Produces <b>hornfels</b> (non-foliated)', 'Regional metamorphism = stress → foliated rocks']),
  ('Foliation', 1, ['= <b>parallel alignment of platy minerals</b> (micas)', 'Caused by <b>differential stress</b>', 'Slaty cleavage → schistosity (mica) → gneissic banding (light/dark)']),
  ('Grade', 0, ['Slate → phyllite → schist → gneiss (low → high)', 'Parent of slate = shale', 'Heated minerals become <b>unstable</b> and change']),
  ('Non-foliated', 0, ['<b>Marble</b> ← limestone (calcite grains grow larger)', '<b>Quartzite</b> ← quartz sandstone', 'Hornfels ← contact metamorphism'])],
 ['contact metamorphism = heat, NOT differential stress → no foliation', 'gneiss = high grade, slate = low grade']),
12: ('Bottom is oldest · Cutter is younger · Wavy line = missing time', [
  ('Principles', 1, ['<b>Superposition</b>: oldest at the bottom', '<b>Cross-cutting</b>: what cuts is younger', '<b>Inclusions</b>: fragments are older than their host · original horizontality']),
  ('Unconformities', 1, ['<b>Angular</b>: tilted layers under flat layers', '<b>Nonconformity</b>: igneous / metamorphic under sedimentary', '<b>Disconformity</b>: parallel sedimentary layers with an erosion surface']),
  ('Dating a sketch', 1, ['Below a dated lava → <b>older than</b> it', 'A dike is <b>younger</b> than every layer it cuts', 'Write the age as "older than X, younger than Y"']),
  ('Fossils', 0, ['<b>Index fossils</b>: widespread, abundant, short time span, easy to identify', 'Fossils tell age + environment of sedimentary rocks']),
  ('Time scale', 0, ['<b>Precambrian → Paleozoic → Mesozoic → Cenozoic</b>', 'Humans appear in the <b>Pleistocene</b> (Quaternary)']),
  ('Older over younger', 0, ['= <b>thrust (reverse) fault</b>'])],
 ['the layer ON TOP of an erosion surface is younger than everything it cuts', 'below a disconformity: flat-lying sedimentary rocks']),
13: ('Each half-life halves it: 50 · 25 · 12.5 · 6.25', [
  ('Half-life', 1, ['Remaining parent = (½)ⁿ → 1 HL <b>50%</b> · 2 <b>25%</b> · 3 <b>12.5%</b> · 4 <b>6.25%</b>', '<b>Age = n × half-life</b>', 'P : D = 1:1 → 1 · 1:3 → 2 · <b>1:7 → 3</b> · 1:15 → 4']),
  ('Decay graph', 1, ['Parent curve falls · daughter curve rises', 'Half-life = time where the parent is at <b>50%</b>', 'Worked: HL 10,000 yr, 12.5% left → 30,000 yr']),
  ('Decay types', 0, ['<b>Beta</b>: atomic number +1, mass number unchanged', '<b>Alpha</b>: 2 protons + 2 neutrons leave (mass −4)']),
  ('Basics', 0, ['Absolute (radiometric) dating uses <b>radioactive decay</b> (not osmosis)', 'C-14 half-life = 5730 yr'])],
 ['1:7 means 1/8 parent left = 3 half-lives, NOT 7', 'find n first, then multiply by the half-life']),
14: ('Oman: C on top · B brought in · A at the base', [
  ('Supersequences', 1, ['<b>C</b> = Tertiary (shallow-marine limestones)', '<b>B</b> = Semail Ophiolite (top) · metamorphic sole · Hawasina (bottom)', '<b>A</b> = Hajar Supergroup over pre-Permian basement · Jabal Akhdar = A']),
  ('Semail Ophiolite', 1, ['Piece of <b>Tethys</b> oceanic lithosphere (crust + upper mantle)', 'Pushed onto Arabia (obducted) in the Late Cretaceous', '<b>Chromite</b> in its peridotite (supersequence B)']),
  ('Ophiolite bottom → top', 1, ['<b>Peridotite</b> (harzburgite, mantle) → Moho', '<b>Layered gabbro</b> → <b>sheeted dykes</b>', '<b>Pillow lavas</b> → pelagic sediments / chert']),
  ('Pillow lava', 1, ['Rounded, <b>convex top</b>', 'Pointed (cusp) <b>base</b> sags into the gap below', '→ tells which way is <b>UP</b>']),
  ('Hawasina', 0, ['Deep-sea sediments', 'Pushed onto the Arabian margin with the ophiolite'])],
 ['the ophiolite lies ABOVE Hawasina, not below', 'order the ophiolite from the bottom: P-G-S-P-S']),
}
NV = {14: 'Oman names: NEEDS VERIFICATION against the doctor\'s slides'}
COL = ['#0e5a57', '#c0392b', '#2c5aa0', '#8e44ad', '#b9770e', '#1e8449', '#6c3483', '#a04000']
CSS = '''@page{size:A4 landscape;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Inter,Tajawal,sans-serif;color:#1d2726}
.pg{width:297mm;height:210mm;position:relative;padding:7mm 8mm 6mm;break-after:page;overflow:hidden}
.hd{display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #0e5a57;padding-bottom:2mm;height:12mm}.hd .t{font-size:19px;font-weight:700}.hd .ar{font-family:Tajawal;direction:rtl}.hd .bd{font-size:11px;background:#eef5f4;border-radius:12px;padding:3px 10px;font-family:Tajawal;direction:rtl}
.map{position:relative;display:grid;grid-template-columns:1fr 64mm 1fr;gap:0 9mm;height:164mm;margin-top:3mm}.col{display:flex;flex-direction:column;justify-content:space-around;gap:3mm}
.br{border:2px solid var(--c);border-radius:10px;padding:2mm 3mm;background:#fff;position:relative;z-index:2}.br h4{margin:0 0 1mm;font-size:13.5px;color:var(--c)}.br h4 .n{display:inline-block;width:17px;height:17px;border-radius:50%;background:var(--c);color:#fff;text-align:center;font-size:11px;line-height:17px;margin-right:4px}
.br ul{margin:0;padding-left:4mm}.br li{font-size:11.2px;line-height:1.36;margin:0.4mm 0}.red{box-shadow:0 0 0 3px #fbe3df}
.ctr{display:flex;align-items:center;justify-content:center;z-index:2}.core{border-radius:50%;width:62mm;height:62mm;background:#0e5a57;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:6mm}
.core .a{font-family:Tajawal;font-size:20px;font-weight:700;direction:rtl}.core .e{font-size:12.5px;opacity:.9;margin-top:1mm}.core .k{font-size:11px;margin-top:3mm;background:#fff;color:#0e5a57;border-radius:8px;padding:2mm;font-weight:700;line-height:1.3}
svg.ln{position:absolute;inset:0;width:100%;height:100%;z-index:1}
.ft{position:absolute;left:8mm;right:8mm;bottom:5mm;display:flex;gap:4mm;font-size:11px}.trap{flex:1;background:#fdf1ee;border-left:4px solid #c0392b;border-radius:6px;padding:1.5mm 3mm}.nv{background:#fff7e0;border-left-color:#b9770e}
.cv{padding:10mm 16mm;direction:rtl;font-family:Tajawal}.cv h1{color:#0e5a57;margin:0 0 3mm;font-size:30px}.cv table{border-collapse:collapse;width:100%;font-size:12.5px;margin-top:3mm}.cv td,.cv th{border-bottom:1px solid #cfd8d6;padding:1.2mm 3mm;text-align:right}.cv .st{background:#eef5f4;border-radius:10px;padding:3mm 6mm;font-size:14px;line-height:1.6;margin-top:3mm}'''
JS = '''<script>window.drawLinks=function(){document.querySelectorAll('.map').forEach(function(m){var r=m.getBoundingClientRect(),c=m.querySelector('.core').getBoundingClientRect(),cx=c.left+c.width/2-r.left,cy=c.top+c.height/2-r.top,s='';
m.querySelectorAll('.br').forEach(function(b){var q=b.getBoundingClientRect(),left=q.left+q.width/2<r.left+r.width/2,x=(left?q.right:q.left)-r.left,y=q.top+q.height/2-r.top,col=getComputedStyle(b).getPropertyValue('--c');
var mx=(cx+x)/2;s+='<path d="M'+cx+','+cy+' C'+mx+','+cy+' '+mx+','+y+' '+x+','+y+'" stroke="'+col+'" stroke-width="5" fill="none" stroke-linecap="round" opacity=".85"/>';});
var v=m.querySelector('svg.ln');v.setAttribute('viewBox','0 0 '+r.width+' '+r.height);v.innerHTML=s;});};</script>'''

def page(i, t):
    hook, brs, traps = M[t]
    k = (len(brs) + 1) // 2
    def box(j, b):
        title, red, facts = b
        return (f'<div class="br{" red" if red else ""}" style="--c:{COL[j % len(COL)]}"><h4><span class="n">{j + 1}</span>{title}{" 🔴" if red else ""}</h4><ul>'
                + ''.join(f'<li>{x}</li>' for x in facts) + '</ul></div>')
    right = ''.join(box(j, b) for j, b in enumerate(brs[:k]))
    left = ''.join(box(j + k, b) for j, b in enumerate(brs[k:]))
    ft = ''.join(f'<div class="trap">⚠️ {x}</div>' for x in traps) + (f'<div class="trap nv">⚠️ {NV[t]}</div>' if t in NV else '')
    return (f'<div class="pg"><div class="hd"><div class="t">{i}. T{t} · {TN[t]}</div><div class="bd">{LVL(t)} أولوية {TP[t]} · نسبته في الفاينل {pct(fin_t[t], FIN_TOT)}%</div><div class="t ar">{TAR[t]}</div></div>'
            f'<div class="map"><svg class="ln"></svg><div class="col">{left}</div><div class="ctr"><div class="core"><div class="a">{TAR[t]}</div><div class="e">{TN[t]}</div><div class="k">🔑 {hook}</div></div></div><div class="col">{right}</div></div>'
            f'<div class="ft">{ft}</div></div>')

BW_CSS = '''.br{border-width:1.6px;border-color:#000!important}.red{box-shadow:none;border-width:3px}.br h4{color:#000}.br h4 .n{background:#000}
.core{background:#fff;color:#000;border:3.5px solid #000}.core .k{background:#000;color:#fff}.hd{border-bottom-color:#000}.hd .bd{background:#fff;border:1px solid #000}
.trap{background:#fff;border:1px solid #000;border-left:4px solid #000}.nv{border-style:dashed}.cv h1{color:#000}.cv .st{background:#fff;border:1.5px solid #000}'''
BW_SUB = [('🔴', '★'), ('🟠', '◆'), ('🟢', '○'), ('⚠️', '<b>!</b>'), ('🔑', '⚑'), ('🧠', ''), ('1️⃣', '1)'), ('2️⃣', '2)'), ('3️⃣', '3)')]

def build(bw=False):
    cover = ('<div class="pg cv"><h1>13 — الخرائط الذهنية 🧠</h1><div style="font-size:16px">خريطة واحدة لكل موضوع، مرتّبة حسب أهميته في الفاينل. كل معلومة فيها تكررت في الاختبارات السابقة.</div>'
             '<div class="st"><b>طريقة الحفظ (3 دقائق لكل خريطة):</b><br>1️⃣ انظر للخريطة دقيقة واحدة: المركز ثم الفروع بالترتيب 1، 2، 3…<br>2️⃣ اقلب الورقة، وارسم الخريطة من ذاكرتك على ورقة بيضاء.<br>'
             '3️⃣ قارن، وأكمل الناقص بقلم أحمر. الناقص هو ما تراجعه في المرة القادمة.<br>🔴 = فرع يأتي كثيرًا في الفاينل · 🔑 = جملة تذكير للموضوع كله · ⚠️ = الفخ الأشهر.</div>'
             '<table><tr><th>#</th><th>الموضوع</th><th>الأولوية</th><th>نسبته في الفاينل</th></tr>'
             + ''.join(f'<tr><td>{i}</td><td>{LVL(t)} T{t} {TAR[t]} <span style="font-family:Inter;font-size:12px">{TN[t]}</span></td><td>{TP[t]}</td><td>{pct(fin_t[t], FIN_TOT)}%</td></tr>' for i, t in enumerate(ORDER, 1))
             + '</table></div>')
    css = CSS + (BW_CSS if bw else '')
    if bw:
        cover = cover.replace('🔴 = فرع', '★ = فرع')
    doc = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>/*FONTS*/{css}</style>{JS}</head><body>{cover}' + ''.join(page(i, t) for i, t in enumerate(ORDER, 1)) + '</body></html>'
    if bw:
        for a, b in BW_SUB: doc = doc.replace(a, b)
        doc = doc.replace("getComputedStyle(b).getPropertyValue('--c')", "'#000'").replace('stroke-width="5"', 'stroke-width="2.4"').replace('opacity=".85"', "stroke-dasharray=\"'+(i++%2?'7 4':'1 0')+'\"").replace("m.querySelectorAll('.br').forEach(function(b){", "var i=0;m.querySelectorAll('.br').forEach(function(b){")
    h = bp.TMP / ('mindmaps_bw.html' if bw else 'mindmaps.html'); h.write_text(doc, encoding='utf-8')
    out = bp.OUT / ('13_MIND_MAPS_BW.pdf' if bw else '13_MIND_MAPS.pdf')
    subprocess.run(['node', str(bp.ROOT / 'platform/scripts/pdf_render_landscape.js'), str(h), str(out)], check=True, cwd=str(bp.ROOT / 'platform'))
    print(out)

if __name__ == '__main__':
    assert set(M) == set(ORDER), set(ORDER) ^ set(M)
    build(); build(bw=True)
