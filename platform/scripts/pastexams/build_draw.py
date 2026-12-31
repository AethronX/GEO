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

def ophiolite():
    x0, x1 = 50, 130
    s = f'<rect x="{x0}" y="15" width="80" height="20" fill="#efe3c4" class="s"/>' + ''.join(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#b9a57a" stroke-width=".8"/>' for y in (21, 27))
    s += f'<rect x="{x0}" y="35" width="80" height="35" fill="#7d8f8a" class="s"/>' + ''.join(f'<path d="M{x},{y} q8,-11 16,0" stroke="#1d2726" fill="none" stroke-width="1"/>' for y in (48, 60) for x in range(x0 + 2, x1 - 12, 16))
    s += f'<rect x="{x0}" y="70" width="80" height="35" fill="#a9b9a4" class="s"/>' + ''.join(f'<line x1="{x}" y1="70" x2="{x}" y2="105" stroke="#1d2726" stroke-width="1"/>' for x in range(x0 + 6, x1, 7))
    s += f'<rect x="{x0}" y="105" width="80" height="40" fill="#c8d2c4" class="s"/>' + ''.join(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#55705f" stroke-width=".9"/>' for y in range(110, 145, 5))
    s += f'<rect x="{x0}" y="145" width="80" height="45" fill="#5f7a52" class="s"/>' + ''.join(f'<text x="{x0+6+(i%6)*12}" y="{158+(i//6)*12}" class="t" fill="#fff">v</text>' for i in range(18))
    s += f'<line x1="{x0-10}" y1="145" x2="{x1+10}" y2="145" stroke="#c0392b" stroke-width="2.2" stroke-dasharray="5 3"/>'
    L = [(25, 'Pelagic sediments / chert'), (52, 'Pillow lavas (basalt)'), (88, 'Sheeted dykes (dolerite)'), (125, 'Layered gabbro'), (148, 'MOHO'), (168, 'Peridotite (harzburgite) = mantle')]
    s += ''.join(f'<line x1="{x1}" y1="{y}" x2="{x1+12}" y2="{y}" stroke="#1d2726" stroke-width=".7"/><text x="{x1+15}" y="{y+3}" class="{"r" if t=="MOHO" else "tb"}">{t}</text>' for y, t in L)
    s += arrow(30, 188, 30, 18) + '<text x="4" y="200" class="r">bottom → top</text>'
    return svg(s, '0 0 290 205')
def oman():
    x0 = 40
    s = f'<rect x="{x0}" y="10" width="90" height="35" fill="#efe3c4" class="s"/>' + ''.join(f'<line x1="{x0}" y1="{y}" x2="{x0+90}" y2="{y}" stroke="#b9a57a"/>' for y in (22, 34))
    s += f'<rect x="{x0}" y="45" width="90" height="42" fill="#5f7a52" class="s"/><rect x="{x0}" y="87" width="90" height="9" fill="#2f3b33" class="s"/>'
    s += f'<rect x="{x0}" y="96" width="90" height="34" fill="#c9b6d6" class="s"/>' + ''.join(f'<line x1="{x0}" y1="{y}" x2="{x0+90}" y2="{y-6}" stroke="#7d5f93" stroke-width=".8"/>' for y in range(104, 132, 6))
    s += f'<rect x="{x0}" y="130" width="90" height="40" fill="#e3ecf6" class="s"/>' + ''.join(f'<line x1="{x0}" y1="{y}" x2="{x0+90}" y2="{y}" stroke="#8fa9c4"/>' for y in (140, 150, 160))
    s += f'<rect x="{x0}" y="170" width="90" height="28" fill="#e9e2ee" class="s"/>' + ''.join(f'<text x="{x0+6+(i%7)*12}" y="{182+(i//7)*11}" class="t">+</text>' for i in range(14))
    s += '<line x1="30" y1="96" x2="140" y2="96" stroke="#c0392b" stroke-width="1.8"/><line x1="30" y1="130" x2="140" y2="130" stroke="#c0392b" stroke-width="1.8"/><text x="2" y="133" class="r" font-size="8">thrust</text>'
    br = lambda y1, y2, t1, t2: f'<path d="M140,{y1} h6 v{y2-y1} h-6" class="s"/><text x="152" y="{(y1+y2)/2-2}" class="tb">{t1}</text><text x="152" y="{(y1+y2)/2+9}" class="t">{t2}</text>'
    s += br(10, 45, 'Supersequence C', 'Tertiary (after emplacement)') + br(45, 130, 'Supersequence B', 'Semail ophiolite / metamorphic sole / Hawasina') + br(130, 198, 'Supersequence A', 'Hajar Supergroup over pre-Permian basement')
    s += ''.join(f'<text x="{x0+45}" y="{y}" class="t" text-anchor="middle" fill="{c}">{t}</text>' for y, t, c in [(30, 'Tertiary limestone', '#1d2726'), (68, 'Semail ophiolite', '#fff'), (94, 'met. sole', '#fff'), (116, 'Hawasina', '#1d2726'), (153, 'Hajar Supergroup', '#1d2726'), (196, 'basement', '#1d2726')])
    return svg(s, '0 0 330 202')
def rockcycle():
    def box(x, y, t, c): return f'<rect x="{x-38}" y="{y-11}" width="76" height="22" rx="6" fill="{c}" class="s"/><text x="{x}" y="{y+3}" class="tb" text-anchor="middle">{t}</text>'
    s = box(165, 22, 'MAGMA', '#f6d3c4') + box(275, 85, 'IGNEOUS', '#f3ead3') + box(230, 172, 'SEDIMENTS', '#efe3c4') + box(100, 172, 'SEDIMENTARY', '#e3ecf6') + box(55, 85, 'METAMORPHIC', '#e9e2ee')
    s += arrow(203, 26, 256, 72) + arrow(270, 97, 240, 160) + arrow(191, 172, 140, 172) + arrow(88, 160, 60, 98) + arrow(66, 73, 128, 28) + f'<line x1="236" y1="85" x2="96" y2="85" stroke="#c0392b" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#a)"/>'
    s += '<text x="232" y="38" class="t">cooling &amp;</text><text x="232" y="48" class="t">crystallization</text><text x="262" y="126" class="t">weathering, erosion,</text><text x="262" y="136" class="t">transport, deposition</text>'
    s += '<text x="165" y="192" class="t" text-anchor="middle">burial, compaction &amp; cementation (lithification)</text><text x="6" y="132" class="t">heat &amp;</text><text x="6" y="142" class="t">pressure</text><text x="70" y="44" class="t">melting</text><text x="166" y="80" class="t" text-anchor="middle">heat &amp; pressure</text>'
    return svg(s, '0 0 330 198')
def psgraph():
    import bisect
    D = [0, 100, 250, 700, 2900, 5150, 6371]; Y = [22, 38, 52, 72, 112, 165, 200]
    def y(d):
        i = max(1, bisect.bisect_left(D, d)); i = min(i, len(D) - 1); d0, d1, y0, y1 = D[i-1], D[i], Y[i-1], Y[i]; return y0 + (d - d0) * (y1 - y0) / (d1 - d0)
    x = lambda v: 40 + v * 13
    P = [(6, 0), (8, 40), (8.1, 100), (7.8, 200), (8.3, 400), (11, 700), (13.7, 2890), (8, 2905), (10.3, 5140), (11.1, 5160), (11.3, 6371)]
    S_ = [(3.5, 0), (4.5, 40), (4.6, 100), (4.3, 200), (4.6, 400), (6, 700), (7.3, 2895)]
    path = lambda pts: 'M' + ' L'.join(f'{x(v):.1f},{y(d):.1f}' for v, d in pts)
    s = '<line x1="40" y1="22" x2="230" y2="22" class="s"/><line x1="40" y1="22" x2="40" y2="200" class="s"/>'
    s += ''.join(f'<text x="{x(v)}" y="16" class="t" text-anchor="middle">{v}</text>' for v in (0, 4, 8, 12)) + '<text x="135" y="8" class="t" text-anchor="middle">velocity (km/s)</text>'
    for d, t in [(100, 'Lithosphere'), (250, 'Asthenosphere (low-velocity zone)'), (2900, '2900 km: outer core LIQUID → S stops, P drops'), (5150, '5150 km: inner core SOLID → P speeds up')]:
        s += f'<line x1="40" y1="{y(d):.1f}" x2="232" y2="{y(d):.1f}" stroke="#999" stroke-dasharray="3 3"/><text x="236" y="{y(d)+3:.1f}" class="t">{t}</text>'
    s += ''.join(f'<text x="36" y="{y(d)+3:.1f}" class="t" text-anchor="end">{d}</text>' for d in (0, 2900, 5150, 6371)) + '<text x="10" y="120" class="t" transform="rotate(-90 10 120)" text-anchor="middle">depth (km)</text>'
    s += f'<path d="{path(P)}" stroke="#2f6f9f" stroke-width="2.2" fill="none"/><path d="{path(S_)}" stroke="#c0392b" stroke-width="2.2" fill="none"/>'
    s += f'<text x="{x(12.2)}" y="{y(1800)}" class="tb" fill="#2f6f9f">P</text><text x="{x(6.6)}" y="{y(1800)}" class="tb" fill="#c0392b">S</text><text x="236" y="{y(1500)}" class="t">Mantle</text><text x="44" y="198" class="t">(depth not to scale)</text>'
    return svg(s, '0 0 420 205')
def decay():
    X = lambda n: 40 + n * 50; Y = lambda p: 160 - p * 1.4
    par = 'M' + ' L'.join(f'{X(n/10):.1f},{Y(100*0.5**(n/10)):.1f}' for n in range(0, 41))
    dau = 'M' + ' L'.join(f'{X(n/10):.1f},{Y(100-100*0.5**(n/10)):.1f}' for n in range(0, 41))
    s = '<line x1="40" y1="160" x2="245" y2="160" class="s"/><line x1="40" y1="160" x2="40" y2="15" class="s"/>'
    s += ''.join(f'<text x="{X(n)}" y="172" class="t" text-anchor="middle">{n}</text>' for n in range(5)) + '<text x="140" y="184" class="t" text-anchor="middle">number of half-lives (time)</text>'
    s += ''.join(f'<text x="36" y="{Y(p)+3}" class="t" text-anchor="end">{p}%</text>' for p in (100, 50, 25)) + f'<text x="36" y="{Y(12.5)+3}" class="t" text-anchor="end">12.5</text>'
    s += f'<path d="{par}" stroke="#2f6f9f" stroke-width="2.4" fill="none"/><path d="{dau}" stroke="#c0392b" stroke-width="2.4" fill="none"/>'
    s += f'<line x1="40" y1="{Y(50)}" x2="{X(1)}" y2="{Y(50)}" stroke="#1d2726" stroke-dasharray="4 3"/><line x1="{X(1)}" y1="{Y(50)}" x2="{X(1)}" y2="160" stroke="#1d2726" stroke-dasharray="4 3"/>'
    s += f'<line x1="40" y1="{Y(25)}" x2="{X(2)}" y2="{Y(25)}" stroke="#999" stroke-dasharray="2 3"/><line x1="{X(2)}" y1="{Y(25)}" x2="{X(2)}" y2="160" stroke="#999" stroke-dasharray="2 3"/>'
    s += f'<text x="{X(2.3)}" y="{Y(22)}" class="tb" fill="#2f6f9f">Parent</text><text x="{X(2.3)}" y="{Y(84)}" class="tb" fill="#c0392b">Daughter</text><text x="{X(1)+4}" y="{Y(56)}" class="t">1 half-life = 50 / 50</text>'
    return svg(s, '0 0 260 188')
def xsection():
    s = '<rect x="40" y="140" width="180" height="28" fill="#c8d2c4" class="s"/><rect x="40" y="114" width="180" height="26" fill="#e3ecf6" class="s"/><rect x="40" y="90" width="180" height="24" fill="#efe3c4" class="s"/>'
    s += '<polygon points="110,168 124,168 124,90 110,90" fill="#7a5c2e"/>'
    s += '<path d="M40,90 ' + ' '.join(f'q7.5,{-4 if j % 2 == 0 else 4} 15,0' for j in range(12)) + '" stroke="#c0392b" stroke-width="2.2" fill="none"/>'
    s += '<rect x="40" y="62" width="180" height="26" fill="#f3ead3" class="s"/><rect x="40" y="44" width="180" height="18" fill="#c4c4c4" class="s"/><rect x="40" y="22" width="180" height="22" fill="#e9e2ee" class="s"/>'
    s += ''.join(f'<text x="{x}" y="{y}" class="tb">{t}</text>' for x, y, t in [(60, 158, 'A'), (60, 131, 'B'), (60, 106, 'C'), (128, 140, 'D dike'), (60, 79, 'E'), (60, 57, 'F lava 60 m.y.'), (60, 37, 'G')])
    s += '<text x="226" y="92" class="r">unconformity</text>'
    s += '<text x="4" y="186" class="tb">oldest → youngest: A, B, C, D (dike cuts A–C), erosion, E, F, G</text><text x="4" y="198" class="t">E is OLDER than 60 m.y. (lies under the lava F) · G is YOUNGER than 60 m.y.</text>'
    return svg(s, '0 0 300 202')
def solar():
    s = '<circle cx="0" cy="60" r="34" fill="#f5c542"/><text x="4" y="64" class="tb">Sun</text>'
    P = [(48, 2.5, 'Mercury'), (66, 4, 'Venus'), (85, 4.3, 'Earth'), (102, 3, 'Mars'), (150, 13, 'Jupiter'), (192, 11, 'Saturn'), (228, 7, 'Uranus'), (258, 7, 'Neptune')]
    s += ''.join(f'<circle cx="{x}" cy="60" r="{r}" fill="{c}" class="s" stroke-width=".8"/><text x="{x}" y="{82 if i % 2 == 0 else 92}" class="t" text-anchor="middle">{n}</text>' for i, ((x, r, n), c) in enumerate(zip(P, ['#b9a57a', '#e3c27a', '#6fa3c9', '#c9734e', '#d9b08c', '#e3cf9a', '#9fd3d6', '#5b7fd1'])))
    s += '<ellipse cx="192" cy="60" rx="17" ry="4" fill="none" stroke="#8a7a52" stroke-width="1.2"/>' + ''.join(f'<circle cx="{112+(i*3)%16}" cy="{50+(i*7)%22}" r=".9" fill="#555"/>' for i in range(18)) + '<text x="118" y="104" class="t" text-anchor="middle">asteroid belt</text>'
    s += '<path d="M40,32 h68" class="s"/><text x="40" y="18" class="tb" font-size="7.5">Terrestrial (inner)</text><text x="40" y="28" class="t" font-size="7">small, rocky, dense</text>'
    s += '<path d="M135,40 h135" class="s"/><text x="140" y="18" class="tb" font-size="7.5">Jovian (outer)</text><text x="140" y="28" class="t" font-size="7">large, gaseous, low density</text>'
    return svg(s, '0 0 280 110')

# (title EN, AR, exam pages [(page, original wording)], final?, sketch, labels to write, one-line rule)
X = [
 ('Normal fault', 'الصدع العادي', 'draw', [(180, 'E- Draw the following: 1-Normal Fault …'), (198, 'Draw and label simple diagrams: Normal fault …'), (204, 'List the three types of faults and explain two of them (support your answer with diagrams)'), (8, 'Q5.C label fault blocks, name structure & force (final)')], True,
  fault(True), 'fault plane · hanging wall (HW) · footwall (FW) · movement arrows · tension arrows', 'الـ HW (الكتلة فوق مستوى الصدع) ينزل. القوة شد (tension)، والحد متباعد (divergent).'),
 ('Reverse / thrust fault', 'الصدع المعكوس', 'draw', [(180, '2- Reverse Fault'), (198, '… Reverse fault'), (204, '(three types of faults, with diagrams)'), (5, 'Nizwa road cut: which fault? (final MCQ)')], True,
  fault(False), 'fault plane · HW · FW · movement arrows · compression arrows', 'الـ HW يصعد. القوة ضغط (compression)، والحد متقارب (convergent). والـ thrust صدع معكوس بزاوية أقل من 45°.'),
 ('Pillow lava (way-up)', 'اللابة الوسائدية', 'draw', [(11, '10.D) Pillow lava is good indicator for the right way up. Draw a diagram to explain this statement.')], True,
  pillow(), 'convex rounded tops · pointed (cusp) bases · arrow “UP”', 'تتكون عندما تنفجر اللابة تحت الماء. القمة المستديرة تدل على الأعلى، والقاعدة المدببة تملأ الفراغ بين الوسائد تحتها.'),
 ('Oman tectono-stratigraphic column', 'عمود عُمان (السلاسل A و B و C)', 'q', [(11, 'Q10 (10 pts): fill in the supersequences'), (76, 'Final 2020: supersequences'), (136, 'Jabal Akhdar core = supersequence A'), (258, '(same)')], True,
  oman(), 'C Tertiary · B Semail ophiolite + metamorphic sole + Hawasina · A Hajar Supergroup + basement', 'الأفيوليت فوق Hawasina وليس تحتها. ⚠ تأكد من الأسماء الدقيقة في ملاحظات الدكتورة (NEEDS VERIFICATION).'),
 ('Ophiolite column', 'تتابع الأفيوليت', 'q', [(11, 'Q10: complete the ophiolite sequence (final)'), (36, 'complete ophiolite sequence (online)')], True,
  ophiolite(), 'peridotite · Moho · layered gabbro · sheeted dykes · pillow lavas · chert', 'رتّب من الأسفل للأعلى، والطالب في الورقة رتّبه بالعكس.'),
 ('Cross-section: order of events & ages', 'المقطع الجيولوجي وترتيب الأحداث', 'q', [(9, 'Q7 (6 pts): ages of layers from dated lava & dikes (final)'), (4, 'dinosaur-bones sketch: closest age (final)'), (26, 'block diagram: cross-cutting statements'), (197, 'oldest / youngest unit')], True,
  xsection(), 'superposition · cross-cutting (dike younger) · unconformity (wavy) · dated lava → “older than / younger than”', 'الجسم الذي يقطع طبقة أحدث منها. والعمر يُكتب بين رقمين.'),
 ('P & S velocity–depth graph', 'رسم سرعات P و S مع العمق', 'q', [(8, 'Q6 (7 pts): label the graph (final)'), (4, 'shadow zone 103°–142° (final MCQ)')], True,
  psgraph(), 'lithosphere · asthenosphere (LVZ) · mantle · 2900 km outer core (S stops) · 5150 km inner core', 'اختفاء S عند 2900 km يعني أن اللب الخارجي سائل. ومنطقة ظل P من 103° إلى 142°.'),
 ('Decay curve', 'منحنى التحلل الإشعاعي', 'q', [(10, 'Q9.C read half-life & age from the graph (final)'), (11, '(continued)')], True,
  decay(), 'parent curve (falls) · daughter curve (rises) · 50% line → 1 half-life · 25% → 2 · 12.5% → 3', 'عمر النصف = الزمن عند 50%. والنسبة 1:7 تعني 3 أعمار نصف.'),
 ('Solar system', 'المجموعة الشمسية', 'q', [(10, 'Q9.B label the planets on the diagram (final)')], True,
  solar(), 'Mercury · Venus · Earth · Mars · asteroid belt · Jupiter · Saturn · Uranus · Neptune', 'الكواكب الداخلية أصغر وأكثف. وPluto ليس كوكبًا.'),
 ('Rock cycle', 'دورة الصخور', 'q', [(164, 'path B (graded ✓)'), (165, 'path A (graded ✓)'), (172, 'path C (graded ✓)'), (196, 'complete the rock cycle (written)')], False,
  rockcycle(), 'magma · igneous · sediments · sedimentary · metamorphic + the process on every arrow', 'اقرأ اتجاه السهم: من sedimentary إلى metamorphic = heat & pressure.'),
 ('Anticline & syncline', 'الطية المحدبة والمقعرة', 'draw', [(180, '5- Anticline'), (198, '… Syncline'), (7, 'Q5.A–B wavelength & amplitude (final)')], True,
  folds(), 'anticline · syncline · limbs · hinge · axial plane · wavelength · amplitude', 'Anticline: أقدم الصخور في المركز. Syncline: أحدث الصخور في المركز. والسعة نصف الارتفاع.'),
 ('Overfold', 'الطية المقلوبة', 'draw', [(180, '6- Overfold'), (198, '… Overfold')], False,
  overfold(), 'axial plane (inclined) · normal limb · overturned limb', 'الجناحان يميلان لنفس الاتجاه، وأحدهما تجاوز الوضع الرأسي.'),
 ('Strike-slip (dextral) fault', 'الصدع الأفقي اليميني', 'draw', [(180, '3- Dextral Fault'), (204, '3) Right-lateral fault (third fault type)'), (170, 'offset row of bamboo (graded ✓)')], False,
  strike(), 'map view · fault line · offset feature (fence/stream) · opposite arrows', 'حركة أفقية على حد تحويلي (transform). قف على أي كتلة: الكتلة المقابلة تحركت لليمين = dextral.'),
 ('Unconformities', 'أنواع عدم التوافق', 'draw', [(198, '… Angular unconformity; Nonconformity'), (180, 'tilting of strata = angular unconformity')], False,
  unconf(), 'wavy erosion surface · rock type above and below · name', 'Angular: طبقات مائلة تحت أفقية. Nonconformity: صخر ناري أو متحول تحت رسوبي. Disconformity: طبقات رسوبية متوازية.'),
 ('Graben & horst', 'الأخدود (Graben)', 'draw', [(180, '4- Graben Structure')], False,
  graben(), 'two normal faults · down-dropped central block · horsts on the sides · tension arrows', 'كتلة هابطة بين صدعين عاديين بسبب الشد. والـ horst كتلة مرتفعة.'),
 ('Earthquake parameters', 'عناصر الزلزال', 'draw', [(200, 'Q6. Draw a figure with labels showing different earthquake parameters as discussed in the class. (4 Points)')], False,
  quake(), 'focus · epicenter · focal depth · epicentral distance · seismic station · seismic waves · fault', 'البؤرة داخل الأرض، والمركز السطحي فوقها مباشرة. والمسافة: d = (ts − tp) ÷ (1/Vs − 1/Vp).'),
]

def build():
    bp.CSS += '''.dr{border:1.5px solid #0e5a57;border-radius:10px;padding:6px 10px;margin:0 0 9px;break-inside:avoid}.dr h3{margin:2px 0 3px;border:0}
.q{font-size:10px}.lab{direction:ltr;text-align:left;font-family:Inter;font-size:10.4px;background:#f3f7f6;border-radius:6px;padding:3px 7px;margin:3px 0}
.grid{display:flex;flex-wrap:wrap;gap:6px}.box{border:1.4px dashed #9cb;border-radius:8px;height:56mm;width:48.6%;position:relative;break-inside:avoid}.box span{position:absolute;top:3px;right:8px;font-size:10px;color:#0e5a57;font-weight:700}
.thumbs{display:flex;flex-wrap:wrap;gap:6px}.thumbs figure{width:48.5%;margin:0}.thumbs img{width:100%;max-height:70mm;object-fit:contain;border:1px solid #cfd8d6}.thumbs figcaption{font-size:9px;text-align:center;font-family:Inter}'''
    rows = []
    for x in X:
        srcs = sorted({source_of(p) for p, _ in x[3]} - {None}); rows.append((x, srcs))
    KIND = {'draw': '✏️ مطلوب رسمها', 'q': '🔍 تأتي كسؤال على الرسم'}
    B = ['<div class="cover"><h1>10 — كل الرسومات ✏️</h1><div class="sub">الرسومات الـ 16 التي ذُكرت في ملف المراجعة الذكية (08)، في ملف واحد. ✏️ = سؤال يطلب رسمها · 🔍 = تأتي كسؤال على الرسم (تسمية، قراءة، إكمال). لكل رسمة: من أين جاءت، ورسم نموذجي، وماذا تكتب عليها.</div>'
         '<table><tr><th>#</th><th>الرسمة</th><th>النوع</th><th>جاءت في</th><th>فاينل</th></tr>' + ''.join(
             f'<tr><td>{i}</td><td>{x[1]} <span class="small en">{x[0]}</span></td><td>{KIND[x[2]]}</td><td class="en">{", ".join("g%03d" % p for p, _ in x[3])}</td><td>{"✓" if x[4] else "—"}</td></tr>' for i, (x, s) in enumerate(rows, 1)) + '</table>'
         '<div class="ok"><b>طريقة المذاكرة (حوالي ساعة):</b> انظر للرسم النموذجي 30 ثانية، ثم ارسمه من الذاكرة في المربعات آخر الملف، ثم قارن.</div>'
         '<div class="note">الرسومات النموذجية من إعدادي لتوضيح الإجابة، وليست من أوراق الاختبار. صور الأسئلة الأصلية في الملفين 04 و09.</div></div>']
    for i, (x, srcs) in enumerate(rows, 1):
        en, ar, kind, ex, fin, sk, labels, rule = x
        B.append(f'<div class="dr"><h3>{i}. {ar} <span class="en" style="font-weight:400">{en}</span> · <span style="font-size:10.5px">{KIND[kind]}</span>{" · <b style=color:#c0392b>جاءت في فاينل</b>" if fin else ""}</h3>'
                 + ''.join(f'<div class="q en"><span class="pg">g{p:03d} · {e(source_of(p))}</span> — {e(t)}</div>' for p, t in ex)
                 + sk + f'<div class="lab"><b>Write on it:</b> {e(labels)}</div><div class="ans">💡 {e(rule)}</div></div>')
    B.append('<h2 class="pb">✍️ ارسم من الذاكرة</h2><div class="grid">' + ''.join(f'<div class="box"><span>{i}. {x[1]}</span></div>' for i, (x, _) in enumerate(rows, 1)) + '</div>')
    bp.render('10_ALL_DRAWINGS', ''.join(B), 'All drawings')

if __name__ == '__main__':
    build()
