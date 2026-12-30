"""T12/T13 application + sketching workbook (cross-sections drawn as SVG)."""
import pathlib
W = 'viewBox="0 0 520 260" width="520" xmlns="http://www.w3.org/2000/svg" font-family="Arial" font-size="15" font-weight="700"'
SS = {'A': '#d9c08f', 'B': '#b7c9a8', 'C': '#e6d6b8', 'D': '#c8b7d6', 'P': '#d9c08f', 'Q': '#b7c9a8', 'R': '#e6d6b8', 'S': '#c8b7d6', 'T': '#f0e3c4'}
def bands(tops, colors, dy=0):
    out = ''
    for i, (t, c) in enumerate(zip(tops, colors)):
        b = tops[i + 1] if i + 1 < len(tops) else 400
        out += f'<rect x="-50" y="{t+dy}" width="650" height="{b-t}" fill="{c}" stroke="#555" stroke-width="0.6"/>'
    return out
wave = lambda y: 'M0,%d ' % y + ' '.join(f'Q{x+15},{y-6} {x+30},{y} T{x+60},{y}' for x in range(0, 520, 60))
# CS-1: faulting, then dike crossing fault, then erosion, then D
f = lambda y: 220 + (y - 70) * 80 / 170
cs1 = f'''<svg {W}><defs><clipPath id="bl"><polygon points="0,70 {f(70)},70 {f(260)},260 0,260"/></clipPath><clipPath id="br"><polygon points="{f(70)},70 520,70 520,260 {f(260)},260"/></clipPath></defs>
<g clip-path="url(#bl)">{bands([20,120,170],[SS['C'],SS['B'],SS['A']])}</g><g clip-path="url(#br)">{bands([20,120,170],[SS['C'],SS['B'],SS['A']],30)}</g>
<polygon points="230,260 252,260 292,70 270,70" fill="#8b3a3a"/>
<line x1="{f(70)}" y1="70" x2="{f(260)}" y2="260" stroke="#000" stroke-width="2.5"/>
<rect x="0" y="20" width="520" height="50" fill="{SS['D']}" stroke="#555" stroke-width="0.6"/><path d="{wave(70)}" fill="none" stroke="#000" stroke-width="2"/>
<text x="60" y="100">C</text><text x="60" y="150">B</text><text x="60" y="210">A</text><text x="420" y="130">C</text><text x="420" y="180">B</text><text x="420" y="240">A</text>
<text x="250" y="50">D</text><text x="296" y="120" fill="#fff">E</text><text x="190" y="230">F</text>
<text x="300" y="215" font-size="18">↓</text><text x="200" y="185" font-size="18">↑</text></svg>'''
# CS-2: tilted P Q R, erosion (angular), S T horizontal, dike X cuts all
tilt = ''.join(f'<polygon points="-50,{a} 600,{a+260} 600,{b+260} -50,{b}" fill="{c}" stroke="#555" stroke-width="0.6"/>' for a, b, c in [(-40, 40, SS['R']), (40, 120, SS['Q']), (120, 400, SS['P'])])
cs2 = f'''<svg {W}><defs><clipPath id="lo"><rect x="0" y="110" width="520" height="150"/></clipPath></defs><g clip-path="url(#lo)">{tilt}</g>
<rect x="0" y="30" width="520" height="40" fill="{SS['T']}" stroke="#555" stroke-width="0.6"/><rect x="0" y="70" width="520" height="40" fill="{SS['S']}" stroke="#555" stroke-width="0.6"/>
<path d="{wave(110)}" fill="none" stroke="#000" stroke-width="2"/><rect x="430" y="30" width="20" height="230" fill="#8b3a3a"/>
<text x="200" y="56">T</text><text x="200" y="96">S</text><text x="60" y="240">P</text><text x="250" y="220">Q</text><text x="400" y="190">R</text><text x="455" y="160">X</text></svg>'''
# CS-3: granite G, nonconformity, H with granite pebbles, J, K, dike Z
plus = ''.join(f'<text x="{x}" y="{y}" fill="#a0525a" font-size="13">+</text>' for x in range(15, 520, 32) for y in range(200, 260, 24))
peb = ''.join(f'<ellipse cx="{x}" cy="{162 - (x % 3) * 4}" rx="7" ry="4" fill="#e7a3a8" stroke="#7a3a40"/>' for x in range(30, 340, 38))
cs3 = f'''<svg {W}><rect x="0" y="40" width="520" height="50" fill="{SS['C']}" stroke="#555" stroke-width="0.6"/><rect x="0" y="90" width="520" height="40" fill="#9fb3a8" stroke="#555" stroke-width="0.6"/>
<rect x="0" y="130" width="520" height="45" fill="#e9d79b" stroke="#555" stroke-width="0.6"/><path d="{wave(175)} L520,260 L0,260 Z" fill="#f2c9cc" stroke="#000" stroke-width="2"/>{plus}{peb}
<rect x="380" y="40" width="20" height="220" fill="#8b3a3a"/>
<text x="200" y="70">K</text><text x="200" y="115">J</text><text x="200" y="152">H</text><text x="200" y="230">G (granite)</text><text x="405" y="110">Z</text></svg>'''
# Correlation columns
def col(x, title, rows):
    s = f'<text x="{x}" y="22">{title}</text>'; y = 30
    for name, fill, fos in rows:
        s += f'<rect x="{x}" y="{y}" width="150" height="55" fill="{fill}" stroke="#333"/><text x="{x+8}" y="{y+24}">{name}</text><text x="{x+8}" y="{y+44}" font-weight="400" font-size="13">{fos}</text>'; y += 55
    return s
cs4 = f'<svg {W}>{col(40,"Site 1",[("L3 limestone",SS["C"],"fossil Z"),("L2 shale","#9fb3a8","fossil Y"),("L1 sandstone",SS["A"],"fossil X")])}{col(320,"Site 2",[("M3 coal","#888","no fossils"),("M2 limestone",SS["C"],"fossil Z"),("M1 shale","#9fb3a8","fossil Y")])}</svg>'

Q, K = [], []
def add(tag, q, a, marks=1): Q.append((tag, q, marks)); K.append((tag, a))
fig = lambda s, cap: f'<figure>{s}<figcaption>{cap}</figcaption></figure>'
Q.append(('H', 'Part 1 — Reading cross-sections (T12 application)', 0))
Q.append(('FIG', fig(cs1, 'Figure 1. A, B, C, D = sedimentary layers · E = igneous dike · F = fault · wavy line = erosion surface'), 0))
add('T12', 'Figure 1: List the events A, B, C, D, E, F and the erosion in order from OLDEST to YOUNGEST.', 'A → B → C → F (faulting) → E (dike intrusion) → erosion → D', 4)
add('T12', 'Figure 1: Is the dike E older or younger than the fault F? Which principle tells you?', 'YOUNGER. E crosses the fault without being offset → cross-cutting relationships (what cuts is younger).', 2)
add('T12', 'Figure 1: What type of fault is F? Explain using the arrows.', 'Normal fault: the hanging wall (right block, above the dipping fault plane) moved DOWN relative to the footwall → tension.', 2)
add('T12', 'Figure 1: Name the type of unconformity between C and D, and why.', 'Disconformity: the layers above and below are parallel; the surface is an irregular erosion surface (time gap).', 2)
add('T12', 'Figure 1 — TRAP: "Layer D is older than the fault F because it is on top." True or False? Explain.', 'FALSE. D is YOUNGER than F: the fault does not cut D, and D is on top (superposition).', 2)
Q.append(('FIG', fig(cs2, 'Figure 2. P, Q, R = tilted layers · S, T = horizontal layers · X = dike'), 0))
add('T12', 'Figure 2: Write the full sequence of events (include tilting and erosion).', 'P → Q → R deposited (horizontal) → tilting → erosion → S → T deposited → X intrudes (cuts everything).', 4)
add('T12', 'Figure 2: Which principle proves that P, Q, R were tilted AFTER they were deposited?', 'Original horizontality — sediments are deposited horizontally, so tilted beds were deformed later.', 1)
add('T12', 'Figure 2: Name the unconformity between R/Q/P and S.', 'Angular unconformity (tilted below, horizontal above).', 1)
add('T12', 'Figure 2: Which is the youngest feature? Which is the oldest layer?', 'Youngest: dike X. Oldest layer: P (bottom of the tilted sequence).', 2)
Q.append(('FIG', fig(cs3, 'Figure 3. G = granite · H = sandstone containing pebbles of granite G · J = shale · K = limestone · Z = dike'), 0))
add('T12', 'Figure 3: Is granite G older or younger than sandstone H? Give TWO pieces of evidence and name the principles.', 'G is OLDER. (1) H contains pebbles of G → inclusions (included pieces are older). (2) G does not intrude H; H was deposited on an eroded G surface → nonconformity.', 3)
add('T12', 'Figure 3: Name the contact between G and H.', 'Nonconformity (sedimentary rock over igneous/metamorphic rock).', 1)
add('T12', 'Figure 3 — TRAP: If the granite contained pieces of sandstone H inside it, what would change?', 'Then the granite would be YOUNGER than H (it intruded H and engulfed pieces = xenoliths).', 2)
Q.append(('FIG', fig(cs4, 'Figure 4. Two sections with index fossils X, Y, Z'), 0))
add('T12', 'Figure 4: Correlate the layers of Site 1 with Site 2.', 'L2 = M1 (fossil Y); L3 = M2 (fossil Z).', 2)
add('T12', 'Figure 4: Which layer is the youngest of all? Which is the oldest? Name the principle used for correlation.', 'Youngest: M3 (coal, above M2 = L3). Oldest: L1 (below L2 = M1). Faunal succession / index fossils.', 3)
add('T12', 'Why is a good index fossil widespread but short-lived?', 'Widespread → found in many places to correlate; short-lived → pins a narrow time interval.', 2)
Q.append(('H', 'Part 2 — Absolute dating calculations (T13 application)', 0))
calc = [
 ('A volcanic rock contains 25% of its original K-40. Half-life of K-40 = 1.3 billion years. What is its age?', '25% = (½)² → n = 2 → 2 × 1.3 = 2.6 billion years.', 2),
 ('A mineral has a daughter-to-parent ratio (D/P) of 7. The half-life is 700 million years. Find the age.', 'D/P = 2ⁿ − 1 = 7 → 2ⁿ = 8 → n = 3 → 3 × 700 = 2100 million years (2.1 Ga).', 2),
 ('A sample started with 800 g of parent isotope. After 3 half-lives, how many grams of parent and of daughter are there?', 'Parent = 800 × ⅛ = 100 g; daughter = 700 g.', 2),
 ('Charcoal from a cave has 12.5% of its original C-14 (t½ = 5730 y). How old is it?', '12.5% = (½)³ → 3 × 5730 = 17,190 years.', 2),
 ('An isotope has a half-life of 10,000 years. What fraction remains after 40,000 years?', 'n = 4 → (½)⁴ = 1/16 = 6.25%.', 1),
 ('After 5 half-lives, what percentage of the parent remains?', '(½)⁵ = 3.125%.', 1),
 ('Parent and daughter atoms in a crystal are equal (1 : 1). How many half-lives have passed?', 'Exactly 1 (D/P = 1).', 1),
 ('D/P = 3 and t½ = 1.3 Ga. Use t = ln(1 + D/P) / λ with λ = 0.693 / t½.', 't = ln 4 / (0.693/1.3) = 1.386 × 1.3 / 0.693 = 2.6 Ga (same as n = 2).', 2),
 ('U-238 (Z = 92, A = 238) emits an alpha particle. Give the new Z and A.', 'Z = 90, A = 234 (Th-234). Alpha: Z − 2, A − 4.', 2),
 ('Th-234 (Z = 90) undergoes beta decay. Give the new Z and A.', 'Z = 91, A = 234 (Pa-234). Beta: Z + 1, A unchanged.', 2),
 ('K-40 (Z = 19) decays to Ar-40 by electron capture. What is the Z of argon? Does A change?', 'Z = 18; A stays 40. Electron capture: Z − 1, A unchanged.', 2),
 ('Figure 3: Granite G gives 300 Ma and dike Z gives 200 Ma. What is the possible age of shale J?', 'Between 300 and 200 Ma: younger than G (below it), older than Z (Z cuts it) → bracketing.', 2),
 ('Why can we not date sandstone H directly with radiometric dating?', 'Its grains came from older rocks; their age = age of the source, not of deposition. Date igneous rocks that bracket it.', 2),
 ('Can C-14 date a 2-billion-year-old granite? Explain.', 'No: C-14 (t½ 5730 y) is only useful up to ~70,000 years and only for organic material.', 2),
 ('A geologist heats a rock to 800 °C. Does the decay rate of its uranium change?', 'No: radioactive decay rate is constant, not affected by temperature or pressure — that is why it is a reliable clock.', 1),
]
for q, a, m in calc: add('T13', q, a, m)
Q.append(('H', 'Part 3 — Tricky True / False (correct the false ones)', 0))
for t, q, a in [
 ('T12', 'A fault that cuts layers A–C but not layer D is older than D.', 'TRUE (cross-cutting + superposition).'),
 ('T12', 'An inclusion is younger than the rock that contains it.', 'FALSE — inclusions are OLDER than the host rock.'),
 ('T12', 'If a dike is offset by a fault, the dike is younger than the fault.', 'FALSE — the dike is OLDER; the fault cut it.'),
 ('T12', 'Tilted sedimentary layers mean that the sediments were deposited on a slope.', 'FALSE — original horizontality: deposited flat, tilted later.'),
 ('T12', 'In a disconformity, the layers above and below the surface are parallel.', 'TRUE.'),
 ('T12', 'Superposition states that the present is the key to the past.', 'FALSE — that is uniformitarianism (Hutton).'),
 ('T13', 'After two half-lives, none of the parent isotope remains.', 'FALSE — 25% remains.'),
 ('T13', 'In electron capture, the atomic number increases by one.', 'FALSE — it DECREASES by one.'),
 ('T13', 'Relative dating gives the age of a rock in years.', 'FALSE — only the order; absolute dating gives years.'),
 ('T13', 'Isotopes of an element have the same number of protons but different numbers of neutrons.', 'TRUE.'),
]: add(t, q + ' (&nbsp;&nbsp;&nbsp;)', a, 2)
Q.append(('H', 'Part 4 — Sketching (label everything)', 0))
for t, q, r, m in [
 ('T12', 'Draw the three types of unconformity side by side and label each.', 'Angular: tilted beds below, horizontal above, erosion surface · Disconformity: parallel beds, irregular erosion surface · Nonconformity: sediments over igneous/metamorphic (+ pattern) · all three named', 6),
 ('T12', 'Draw a cross-section with horizontal layers A (bottom), B, C; a dike that cuts A and B only; and a fault that cuts all three layers AND the dike. Then write the sequence.', 'Layers in correct order · dike stops at the base of C (so C was deposited after the dike) · fault offsets A, B, C and the dike · sequence: A → B → dike → C → fault', 5),
 ('T12', 'Draw two sketches to show the principle of inclusions: (a) granite younger than sandstone, (b) granite older than sandstone.', '(a) sandstone pieces (xenoliths) inside granite, granite intrudes sandstone · (b) granite pebbles at base of sandstone over eroded granite · both labelled with "older/younger"', 4),
 ('T12', 'Draw two rock columns from two sites and show correlation lines using an index fossil.', 'Two columns · same fossil symbol in one layer of each · correlation line joining them · title/labels', 3),
 ('T13', 'Draw the radioactive decay curve: % parent remaining (y-axis) vs number of half-lives (x-axis, 0–4). Add the daughter curve.', 'Axes labelled · parent points 100, 50, 25, 12.5, 6.25 · smooth decreasing curve (not a straight line) · daughter curve rising (0, 50, 75, 87.5) · crossing at 1 half-life (50%)', 5),
 ('T13', 'Draw simple atom diagrams (protons/neutrons) to show alpha decay, beta decay and electron capture, with the change in Z and A.', 'Alpha: Z−2, A−4 (2p+2n leave) · Beta: neutron → proton, Z+1, A same · EC: proton + electron → neutron, Z−1, A same', 6),
]: add(t, q + '<div class="box"></div>', 'Marking: ' + ' | '.join(x.strip() for x in r.split('·')), m)
total = sum(m for _, _, m in Q)
CSS = '''@page{size:A4}body{font:11pt/1.45 Arial,sans-serif;color:#14201f}h1{color:#0f5c5c;font-size:19pt;margin:0}h2{background:#0f5c5c;color:#fff;padding:5px 10px;border-radius:6px;font-size:13pt;margin:18px 0 8px;break-after:avoid}
.q{margin:0 0 10px;break-inside:avoid}.t{display:inline-block;background:#dcecea;color:#0f5c5c;font-weight:700;font-size:8.5pt;border-radius:9px;padding:0 7px;margin-right:6px}.mk{color:#5d6b69;font-size:9pt}
figure{margin:8px 0 10px;text-align:center;break-inside:avoid;break-after:avoid}figcaption{font-size:9.5pt;color:#5d6b69}.box{height:190px;border:1.5px dashed #9fb0ad;border-radius:8px;margin-top:6px}.ans{height:38px;border-bottom:1px solid #cfd6d4}
.disc{background:#fdf1db;color:#7a4d00;padding:8px 10px;border-radius:6px;font-size:9.5pt}.k{margin:0 0 7px;break-inside:avoid}'''
body, n = [], 0
for tag, q, m in Q:
    if tag == 'H': body.append(f'<h2>{q}</h2>')
    elif tag == 'FIG': body.append(q)
    else:
        n += 1; body.append(f'<div class="q"><span class="t">{tag}</span><b>{n}.</b> {q} <span class="mk">[{m}]</span>' + ('' if 'class="box"' in q or 'nbsp' in q else '<div class="ans"></div>') + '</div>')
head = f'<h1>T12 + T13 Application & Sketching Workbook</h1><p>ERSC 2101 · {n} questions · {total} marks · 4 cross-sections</p><p class="disc">Practice built from the study guide (Topics 12–13 and Lab 10 methods). Figures are original schematic drawings, not exam figures.</p>'
d = pathlib.Path('/home/user/GEO/exam-prep/mock-exams')
(d / 'T12_T13_WORKBOOK.html').write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>T12 T13 Workbook</title><style>{CSS}</style></head><body>{head}{"".join(body)}</body></html>')
keyb = ''.join(f'<div class="k"><span class="t">{t}</span><b>{i}.</b> {a}</div>' for i, (t, a) in enumerate(K, 1))
figs = ''.join(fig(s, c) for s, c in [(cs1, 'Figure 1'), (cs2, 'Figure 2'), (cs3, 'Figure 3')])
(d / 'T12_T13_WORKBOOK_KEY.html').write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Key</title><style>{CSS}</style></head><body><h1>T12 + T13 Workbook — Answer Key</h1><p class="disc">Method for cross-sections: superposition → tilting/folding after deposition → what cuts is younger → unconformity = erosion then new deposition → write oldest to youngest.</p>{keyb}</body></html>')
print(n, total)
