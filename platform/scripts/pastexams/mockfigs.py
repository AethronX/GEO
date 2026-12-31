# SVG figures for the three practice finals (my own drawings, modeled on the figure types of the past written final).
import math
ST = '<style>.s{stroke:#111;stroke-width:1.3;fill:none}.t{font:10px "Liberation Serif",serif;fill:#111}.tb{font:bold 10px "Liberation Serif",serif;fill:#111}.sm{font:8.5px "Liberation Serif",serif;fill:#111}</style>'
DEF = ('<defs><pattern id="dots" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.1" fill="#111"/></pattern>'
       '<pattern id="hz" width="8" height="5" patternUnits="userSpaceOnUse"><line x1="0" y1="2.5" x2="8" y2="2.5" stroke="#111" stroke-width=".6"/></pattern>'
       '<pattern id="vl" width="4" height="8" patternUnits="userSpaceOnUse"><line x1="2" y1="0" x2="2" y2="8" stroke="#111" stroke-width=".6"/></pattern>'
       '<pattern id="br" width="16" height="8" patternUnits="userSpaceOnUse"><path d="M0,0h16M0,4h16M4,0v4M12,4v4" stroke="#111" stroke-width=".6" fill="none"/></pattern>'
       '<pattern id="pl" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M5,2v6M2,5h6" stroke="#111" stroke-width=".7"/></pattern>'
       '<pattern id="vv" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M2,3l3,5l3,-5" stroke="#111" stroke-width=".7" fill="none"/></pattern>'
       '<pattern id="cr" width="8" height="8" patternUnits="userSpaceOnUse"><path d="M0,8L8,0" stroke="#111" stroke-width=".6"/></pattern>'
       '<marker id="ar" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#111"/></marker>'
       '<marker id="al" markerWidth="8" markerHeight="8" refX="1" refY="4" orient="auto"><path d="M8,0 L0,4 L8,8 z" fill="#111"/></marker></defs>')
def svg(body, w, h, mh=None):
    st = f'height:{mh}mm;width:auto;max-width:100%;' if mh else 'width:100%;'
    return f'<svg viewBox="0 0 {w} {h}" style="{st}display:block;margin:4px auto">{ST}{DEF}{body}</svg>'

def volcano(kind):  # 'shield' broad gentle / 'strato' steep
    if kind == 'shield': p = 'M10,120 C80,112 150,62 250,58 C350,62 420,112 490,120 Z'
    else: p = 'M120,120 C190,112 225,60 250,22 C275,60 310,112 380,120 Z'
    trees = ''.join(f'<path d="M{x},120 l4,-9 l4,9 z" fill="#111"/>' for x in range(14, 486, 22))
    return svg(f'<path d="{p}" fill="#555"/><line x1="0" y1="120" x2="500" y2="120" class="s"/>{trees}', 500, 128, 32)

def roadcut(kind):  # 'thrust' older over younger, 'normal' hanging wall down
    L = [('url(#br)', 'D'), ('url(#dots)', 'C'), ('url(#vl)', 'B'), ('url(#hz)', 'A')]  # top→bottom, A oldest
    s = ''
    if kind == 'thrust':
        U = [('url(#br)', 'D'), ('url(#dots)', 'C'), ('url(#vl)', 'B'), ('url(#hz)', 'A')]
        def stack(dy):
            out = ''
            for i, (pat, n) in enumerate(U):
                y0 = 20 + i * 35 - dy; y1 = y0 + 35 if i < 3 else 400
                out += f'<rect x="0" y="{y0}" width="500" height="{y1-y0}" fill="{pat}" stroke="#111" stroke-width=".8"/>'
            return out
        s += '<clipPath id="fw"><polygon points="60,160 340,20 500,20 500,160"/></clipPath><clipPath id="hw"><polygon points="0,20 340,20 60,160 0,160"/></clipPath>'
        s += f'<g clip-path="url(#fw)">{stack(0)}</g><g clip-path="url(#hw)">{stack(70)}</g>'
        s += '<line x1="60" y1="160" x2="340" y2="20" stroke="#111" stroke-width="2.4"/>'
        s += ''.join(f'<text x="470" y="{42+i*35}" class="tb" style="paint-order:stroke;stroke:#fff;stroke-width:3px">{n}</text>' for i, (_, n) in enumerate(U))
        s += '<text x="20" y="42" class="tb" style="paint-order:stroke;stroke:#fff;stroke-width:3px">B</text><text x="20" y="100" class="tb" style="paint-order:stroke;stroke:#fff;stroke-width:3px">A</text>'
    else:
        for i, (pat, n) in enumerate(L):
            s += f'<polygon points="0,{20+i*35} {200+ (i*35)*0.6:.0f},{20+i*35} {200+((i+1)*35)*0.6:.0f},{55+i*35} 0,{55+i*35}" fill="{pat}" stroke="#111" stroke-width=".8"/>'
        for i, (pat, n) in enumerate(L):
            y0 = 55 + i * 35; y1 = y0 + 35
            if y0 >= 160: break
            y1 = min(y1, 160)
            s += f'<polygon points="{200+(y0-20)*0.6:.0f},{y0} 500,{y0} 500,{y1} {200+(y1-20)*0.6:.0f},{y1}" fill="{pat}" stroke="#111" stroke-width=".8"/>'
        s += '<polygon points="200,20 500,20 500,55 221,55" fill="#fff"/>'
        s += '<line x1="200" y1="20" x2="284" y2="160" stroke="#111" stroke-width="2.4"/>'
        s += ''.join(f'<text x="20" y="{42+i*35}" class="tb">{n}</text>' for i, (_, n) in enumerate(L))
        s += ''.join(f'<text x="470" y="{77+i*35}" class="tb">{n}</text>' for i, (_, n) in enumerate(L[:3]))
    s += '<rect x="0" y="20" width="500" height="140" class="s"/>'
    return svg(s, 500, 166, 44)

def offset_map():
    s = '<rect x="20" y="10" width="460" height="140" class="s"/><line x1="20" y1="80" x2="480" y2="80" stroke="#111" stroke-width="2.4"/>'
    s += '<line x1="300" y1="10" x2="300" y2="80" stroke="#111" stroke-width="3" stroke-dasharray="7 4"/><line x1="200" y1="80" x2="200" y2="150" stroke="#111" stroke-width="3" stroke-dasharray="7 4"/>'
    s += '<text x="308" y="40" class="t">row of trees</text><text x="208" y="125" class="t">row of trees</text><text x="400" y="74" class="t">fault</text><text x="28" y="24" class="sm">map view (from above)</text>'
    s += '<text x="455" y="30" class="tb">N</text><line x1="460" y1="50" x2="460" y2="34" stroke="#111" marker-end="url(#ar)"/>'
    return svg(s, 500, 156, 40)

def cartoon(spec):
    """Simple dating cartoon. spec: list of drawn units handled by kind."""
    k = spec
    s = ''
    if k == 'M1':   # granite (120) below nonconformity; shale with bones above; basalt dike 40 cuts shale; sandstone on top not cut
        s += '<rect x="20" y="110" width="360" height="60" fill="url(#pl)" stroke="#111"/>'
        s += '<rect x="20" y="60" width="360" height="50" fill="url(#hz)" stroke="#111"/><rect x="20" y="30" width="360" height="30" fill="url(#dots)" stroke="#111"/>'
        s += '<path d="M20,110 q15,-5 30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0" stroke="#111" stroke-width="2" fill="none"/>'
        s += '<polygon points="230,170 248,170 248,60 230,60" fill="#111"/>'
        s += '<text x="120" y="88" class="tb">✕✕</text>'
        leg = [('url(#dots)', 'Sandstone'), ('url(#hz)', 'Shale (with dinosaur bones ✕✕)'), ('#111', 'Basalt dike: 40 ± 1 m.y.'), ('url(#pl)', 'Granite: 120 ± 2 m.y.')]
    elif k == 'M2':  # granite 90 intrudes shale with baked zone; lava 30 on top of erosion surface
        s += '<rect x="20" y="40" width="360" height="130" fill="url(#hz)" stroke="#111"/>'
        s += '<path d="M120,170 C120,110 170,90 200,90 C230,90 280,110 280,170 Z" fill="#ddd" stroke="#111" stroke-width="5" stroke-opacity=".35"/><path d="M120,170 C120,110 170,90 200,90 C230,90 280,110 280,170 Z" fill="url(#pl)" stroke="#111"/>'
        s += '<rect x="20" y="22" width="360" height="18" fill="#444" stroke="#111"/><text x="300" y="70" class="tb">✕✕</text>'
        leg = [('#444', 'Lava flow: 30 ± 1 m.y.'), ('url(#hz)', 'Shale (with dinosaur bones ✕✕)'), ('url(#pl)', 'Granite: 90 ± 2 m.y. (grey rim = baked zone)')]
    else:            # M3: dike 100 cuts lower sandstone, truncated by erosion surface; shale above; lava 60 on top
        s += '<rect x="20" y="110" width="360" height="60" fill="url(#dots)" stroke="#111"/><polygon points="200,170 216,170 216,110 200,110" fill="#111"/>'
        s += '<path d="M20,110 q15,-5 30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0 t30,0" stroke="#111" stroke-width="2" fill="none"/>'
        s += '<rect x="20" y="50" width="360" height="60" fill="url(#hz)" stroke="#111"/><rect x="20" y="30" width="360" height="20" fill="#444" stroke="#111"/><text x="100" y="85" class="tb">✕✕</text>'
        leg = [('#444', 'Lava flow: 60 ± 1 m.y.'), ('url(#hz)', 'Shale (with dinosaur bones ✕✕)'), ('#111', 'Dike: 100 ± 2 m.y.'), ('url(#dots)', 'Sandstone')]
    s += ''.join(f'<rect x="395" y="{30+i*30}" width="26" height="18" fill="{f}" stroke="#111"/><text x="428" y="{43+i*30}" class="sm">{t}</text>' for i, (f, t) in enumerate(leg))
    return svg(s, 600, 178, 46)

def sine(H, D, n_wl):
    """fold profile; H = crest-to-trough height (m), D = horizontal distance shown between the first and last crest (n_wl wavelengths)."""
    W = 420; wl = W / (n_wl + 0.5); A = 38; y0 = 75; x0 = 40
    pts = ' '.join(f'{x0+i:.1f},{y0 - A*math.cos(2*math.pi*i/wl):.1f}' for i in range(0, int(W)+1, 2))
    s = f'<polyline points="{pts}" stroke="#111" stroke-width="2" fill="none"/><line x1="{x0}" y1="{y0}" x2="{x0+W}" y2="{y0}" stroke="#111" stroke-dasharray="3 3" stroke-width=".7"/>'
    xc = x0 + wl * n_wl
    s += f'<line x1="{x0}" y1="18" x2="{xc}" y2="18" stroke="#111" marker-start="url(#al)" marker-end="url(#ar)"/><text x="{(x0+xc)/2}" y="13" class="tb" text-anchor="middle">{D} m</text>'
    s += f'<line x1="{x0}" y1="{y0-A}" x2="{x0}" y2="22" stroke="#111" stroke-width=".6"/><line x1="{xc}" y1="{y0-A}" x2="{xc}" y2="22" stroke="#111" stroke-width=".6"/>'
    xt = x0 + wl / 2; xr = x0 + W + 22
    s += f'<line x1="{x0}" y1="{y0-A}" x2="{xr}" y2="{y0-A}" stroke="#111" stroke-width=".6"/><line x1="{xt}" y1="{y0+A}" x2="{xr}" y2="{y0+A}" stroke="#111" stroke-width=".6"/>'
    s += f'<line x1="{xr-8}" y1="{y0-A}" x2="{xr-8}" y2="{y0+A}" stroke="#111" marker-start="url(#al)" marker-end="url(#ar)"/><text x="{xr-4}" y="{y0+4}" class="tb">{H} m</text>'
    return svg(s, 520, 125, 34)

def fold3d(kind, plunge):
    """block-style fold. kind: open / tight / isoclinal ; axial: 'up' upright, 'inc' inclined, 'rec' recumbent"""
    tight, ax = kind
    W = {'open': 60, 'tight': 30, 'isoclinal': 16}[tight]
    sh = {'up': 0, 'inc': 0.55, 'ov': 1.3}[ax]
    def arch(dy, sc=1.0):
        pts = []
        for i in range(-20, 21):
            t = i / 20; y = -70 * sc * (math.cos(t * math.pi / 2) ** (1 if tight == 'open' else 3 if tight == 'tight' else 6))
            x = t * W * (1 if tight == 'open' else 1.0)
            if tight != 'open': x = t * W
            y2 = y + dy
            pts.append((x + sh * (y), y2))
        return pts
    def P(pts, ox, oy): return ' '.join(f'{ox+x:.1f},{oy+y:.1f}' for x, y in pts)
    ox, oy = 80, 120; s = ''
    bx, by = (70, -35) if not plunge else (85, -10)
    for k, dy in enumerate((0, 12, 24)):
        a = arch(-dy)
        s += f'<polyline points="{P(a, ox, oy)}" stroke="#111" stroke-width="1.6" fill="none"/>'
        sc = 1.0 if not plunge else 0.25
        b = arch(-dy * sc, sc)
        s += f'<polyline points="{P(b, ox+bx, oy+by)}" stroke="#111" stroke-width="1" fill="none" stroke-dasharray="{"0" if not plunge else "0"}"/>'
        if k == 0:
            top_a = min(a, key=lambda p: p[1]); top_b = min(b, key=lambda p: p[1])
            s += f'<line x1="{ox+top_a[0]:.1f}" y1="{oy+top_a[1]:.1f}" x2="{ox+bx+top_b[0]:.1f}" y2="{oy+by+top_b[1]:.1f}" stroke="#111" stroke-width="1"/>'
            for end in (0, -1):
                s += f'<line x1="{ox+a[end][0]:.1f}" y1="{oy+a[end][1]:.1f}" x2="{ox+bx+b[end][0]:.1f}" y2="{oy+by+b[end][1]:.1f}" stroke="#111" stroke-width="1"/>'
    # axial plane trace on front face
    s += f'<line x1="{ox + sh*(-95):.1f}" y1="{oy-95}" x2="{ox + sh*(20):.1f}" y2="{oy+20}" stroke="#111" stroke-dasharray="5 3"/>'
    s += f'<line x1="0" y1="{oy+22}" x2="260" y2="{oy+22}" stroke="#111" stroke-width=".6"/>'
    return svg(s, 260, 150, 40)

def fault_xs(kind, letters=('X', 'Y', 'Z')):
    """cross-section of a fault with offset beds, no arrows; letters mark hanging wall, footwall, fault plane."""
    X, Y, Z = letters
    s = '<rect x="10" y="20" width="240" height="130" class="s"/>'
    if kind in ('normal', 'reverse'):
        d = 25 if kind == 'normal' else -25   # hanging wall offset (down positive)
        # fault plane from (100,20) to (160,150), hanging wall = right side (above the dipping plane)
        for y in (55, 100):
            s += f'<polygon points="10,{y} {100+(y-20)*60/130:.1f},{y} {100+(y+12-20)*60/130:.1f},{y+12} 10,{y+12}" fill="url(#dots)" stroke="#111" stroke-width=".7"/>'
            yy = y + d
            s += f'<polygon points="{100+(yy-20)*60/130:.1f},{yy} 250,{yy} 250,{yy+12} {100+(yy+12-20)*60/130:.1f},{yy+12}" fill="url(#dots)" stroke="#111" stroke-width=".7"/>'
        s += '<line x1="100" y1="20" x2="160" y2="150" stroke="#111" stroke-width="2.4"/>'
        s += f'<text x="40" y="140" class="tb">{Y}</text><text x="210" y="140" class="tb">{X}</text><text x="118" y="48" class="tb">{Z}</text>'
    elif kind == 'graben':
        for (x1, x2, y) in ((10, None, 60), (None, 250, 60)):
            pass
        s += '<polygon points="10,60 74,60 77.5,72 10,72" fill="url(#dots)" stroke="#111" stroke-width=".7"/><polygon points="186,60 250,60 250,72 182.5,72" fill="url(#dots)" stroke="#111" stroke-width=".7"/>'
        s += '<polygon points="85,95 175,95 171.5,107 88.5,107" fill="url(#dots)" stroke="#111" stroke-width=".7"/>'
        s += '<line x1="60" y1="20" x2="100" y2="150" stroke="#111" stroke-width="2.4"/><line x1="200" y1="20" x2="160" y2="150" stroke="#111" stroke-width="2.4"/>'
        s += f'<text x="124" y="140" class="tb">{X}</text><text x="25" y="140" class="tb">{Y}</text><text x="226" y="140" class="tb">{Y}</text><text x="56" y="45" class="tb">{Z}</text>'
    return svg(s, 260, 156, 40)

def ps_graph():
    import bisect
    D = [0, 100, 250, 700, 2900, 5150, 6371]; Yp = [30, 46, 60, 80, 150, 215, 245]
    def y(d):
        i = min(max(1, bisect.bisect_left(D, d)), len(D) - 1); d0, d1, y0, y1 = D[i-1], D[i], Yp[i-1], Yp[i]; return y0 + (d - d0) * (y1 - y0) / (d1 - d0)
    x = lambda v: 50 + v * 15
    P = [(6, 0), (8, 40), (8.1, 100), (7.8, 200), (8.3, 400), (11, 700), (13.7, 2890), (8, 2905), (10.3, 5140), (11.1, 5160), (11.3, 6371)]
    S = [(3.5, 0), (4.5, 40), (4.6, 100), (4.3, 200), (4.6, 400), (6, 700), (7.3, 2895)]
    path = lambda pts: 'M' + ' L'.join(f'{x(v):.1f},{y(d):.1f}' for v, d in pts)
    s = '<rect x="50" y="30" width="225" height="215" fill="#e9e9e9" stroke="#111"/>'
    s += ''.join(f'<text x="{x(v)}" y="25" class="sm" text-anchor="middle">{v}</text>' for v in (0, 2, 4, 6, 8, 10, 12, 14)) + '<text x="162" y="12" class="tb" text-anchor="middle">Velocity (km/sec)</text>'
    s += ''.join(f'<text x="46" y="{y(d)+3:.1f}" class="sm" text-anchor="end">{d}</text>' for d in (0, 1000, 2000, 2900, 4000, 5150, 6000)) + '<text x="14" y="140" class="sm" transform="rotate(-90 14 140)" text-anchor="middle">Depth (km)</text>'
    s += f'<path d="{path(P)}" stroke="#111" stroke-width="2" fill="none"/><path d="{path(S)}" stroke="#111" stroke-width="2" fill="none"/>'
    s += f'<text x="{x(10)}" y="{y(4300)}" class="sm">(6) ______ waves</text><text x="{x(0.3)}" y="{y(2300)}" class="sm">(7) ______ waves</text>'
    for n, d in ((1, 50), (2, 175), (3, 1600), (4, 4000), (5, 5800)):
        s += f'<line x1="275" y1="{y(d):.1f}" x2="290" y2="{y(d):.1f}" stroke="#111" stroke-width=".6"/><text x="294" y="{y(d)+3:.1f}" class="t">({n}) ____________________</text>'
    for d in (100, 250, 2900, 5150):
        s += f'<line x1="50" y1="{y(d):.1f}" x2="275" y2="{y(d):.1f}" stroke="#111" stroke-dasharray="3 3" stroke-width=".6"/>'
    s += '<text x="56" y="241" class="sm">(depth axis not to scale)</text>'
    return svg(s, 430, 252, 92)

def xsec(spec):
    """Geologic cross-section. spec keys: lower ('tilt' | 'flat' | 'granite'), X (dike X date or None), lava, Y (dike Y date), Ystop (letter index top cut)."""
    s = ''; lw = spec['lower']
    if lw == 'granite':
        s += '<rect x="40" y="150" width="240" height="70" fill="url(#pl)" stroke="#111"/>'
        s += f'<text x="150" y="200" class="tb" style="paint-order:stroke;stroke:#fff;stroke-width:3px">Granite H: {spec["G"]} m.y.</text>'
    elif lw == 'flat':
        for i, (pat, n) in enumerate(spec['low']):
            s += f'<rect x="40" y="{196-i*23}" width="240" height="23" fill="{pat}" stroke="#111" stroke-width=".7"/>'
    else:
        s += '<clipPath id="cl"><rect x="40" y="150" width="240" height="70"/></clipPath><g clip-path="url(#cl)">'
        pats = [p for p, _ in spec['low']]
        for i in range(-8, 16):
            s += f'<polygon points="{40+i*22},150 {62+i*22},150 {22+i*22},220 {0+i*22},220" fill="{pats[i % 3]}" stroke="#111" stroke-width=".6"/>'
        s += '</g>'
    if spec.get('X'):
        s += f'<polygon points="210,220 226,220 226,150 210,150" fill="#111"/><text x="234" y="205" class="sm" transform="rotate(-90 234 205)">Dike X: {spec["X"]} m.y.</text>'
    s += '<path d="M40,150 ' + ' '.join(f'q5,{-4 if j % 2 == 0 else 4} 10,0' for j in range(24)) + '" stroke="#111" stroke-width="2.2" fill="none"/>'
    up = spec['up']  # bottom→top list of (pattern, letter, height)
    y = 150
    tops = []
    for pat, n, h in up:
        s += f'<rect x="40" y="{y-h}" width="240" height="{h}" fill="{pat}" stroke="#111" stroke-width=".7"/>'
        if n.startswith('lava'):
            s += f'<text x="120" y="{y-h/2+3}" class="tb" style="paint-order:stroke;stroke:#fff;stroke-width:3px">Lava flow {spec["lava"]} m.y.</text>'
        tops.append((n, y - h, y)); y -= h
    ytop = dict((n, (a, b)) for n, a, b in tops)[spec['Ystop']][0]
    s += f'<polygon points="90,220 106,220 106,{ytop} 90,{ytop}" fill="#555" stroke="#111" stroke-width=".6"/><text x="100" y="212" class="sm" transform="rotate(-90 100 212)" style="fill:#fff">Dike Y: {spec["Y"]} m.y.</text>'
    s += '<rect x="40" y="{0}" width="240" height="{1}" class="s"/>'.format(y, 220 - y)
    lab = [(n, (a + b) / 2) for n, a, b in tops if not n.startswith('lava')] + [('M', 150)]
    if lw == 'granite': lab.append((spec['low'][0][1], 190))
    else: lab += [(n, 207 - i * 23) for i, (_, n) in enumerate(spec['low'])]
    s += ''.join(f'<line x1="280" y1="{yy:.1f}" x2="292" y2="{yy:.1f}" stroke="#111" stroke-width=".6"/><text x="296" y="{yy+4:.1f}" class="tb">{n}</text>' for n, yy in lab)
    return svg(s, 330, 226, 80)

def solar_blank():
    s = '<path d="M0,10 A70,70 0 0 1 0,150" fill="#ddd" stroke="#111"/><path d="M0,10 C60,30 60,130 0,150" fill="#ddd" stroke="#111"/><text x="14" y="84" class="tb">S u n</text>'
    P = [(70, 3), (92, 5), (116, 5.5), (138, 4), (190, 16), (248, 13), (300, 9), (345, 9)]
    for i, (x, r) in enumerate(P):
        s += f'<circle cx="{x}" cy="80" r="{r}" fill="#222"/><text x="{x}" y="{80-r-8 if i%2==0 else 80+r+15}" class="tb" text-anchor="middle">{i+1}</text>'
    s += '<ellipse cx="248" cy="80" rx="24" ry="5" fill="none" stroke="#111"/>' + ''.join(f'<circle cx="{155+(i*5)%18}" cy="{64+(i*11)%32}" r="1" fill="#111"/>' for i in range(16))
    return svg(s, 370, 160, 46)

def rockcycle_blank():
    def box(x, y, t): return f'<rect x="{x-46}" y="{y-12}" width="92" height="24" rx="5" fill="#fff" stroke="#111"/><text x="{x}" y="{y+4}" class="tb" text-anchor="middle">{t}</text>'
    s = box(185, 22, 'MAGMA') + box(320, 95, '(1) __________') + box(270, 190, 'SEDIMENTS') + box(100, 190, '(2) __________') + box(50, 95, '(3) __________')
    A = lambda x1, y1, x2, y2: f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#111" stroke-width="1.4" marker-end="url(#ar)"/>'
    s += A(232, 28, 300, 80) + A(316, 108, 285, 176) + A(222, 190, 150, 190) + A(88, 176, 58, 110) + A(66, 82, 140, 30)
    s += '<text x="272" y="44" class="t">(4) ____________</text><text x="300" y="145" class="t">weathering, erosion,</text><text x="300" y="157" class="t">transport, deposition</text>'
    s += '<text x="186" y="214" class="t" text-anchor="middle">(5) ____________________</text><text x="2" y="150" class="t">(6) ___________</text><text x="66" y="48" class="t">melting</text>'
    return svg(s, 400, 222, 62)

def quake_blank():
    s = '<rect x="10" y="40" width="300" height="130" fill="#eee"/><line x1="10" y1="40" x2="310" y2="40" class="s"/><line x1="70" y1="170" x2="115" y2="80" stroke="#111" stroke-width="2"/>'
    s += '<circle cx="95" cy="122" r="24" class="s" stroke-dasharray="3 3"/><circle cx="95" cy="122" r="44" class="s" stroke-dasharray="3 3"/><circle cx="95" cy="122" r="4" fill="#111"/>'
    s += '<line x1="95" y1="40" x2="95" y2="118" stroke="#111" stroke-dasharray="5 3"/><line x1="95" y1="122" x2="262" y2="42" stroke="#111"/><polygon points="258,40 262,28 266,40" fill="#111"/><circle cx="95" cy="40" r="3.5" fill="#111"/>'
    s += '<line x1="97" y1="24" x2="258" y2="24" stroke="#111" marker-start="url(#al)" marker-end="url(#ar)"/>'
    L = [(70, 12, '(1) ________'), (150, 16, '(2) ________________'), (240, 52, '(3) ____________'), (102, 140, '(4) ____________'), (100, 82, '(5) __________'), (20, 185, '(6) ________')]
    s += ''.join(f'<text x="{x}" y="{yy}" class="t">{t}</text>' for x, yy, t in L)
    return svg(s, 320, 192, 56)

def decay(hl, xmax, step):
    X = lambda t: 50 + t / xmax * 250; Yv = lambda p: 170 - p * 1.5
    s = '<line x1="50" y1="170" x2="305" y2="170" class="s"/><line x1="50" y1="170" x2="50" y2="15" class="s"/>'
    s += ''.join(f'<line x1="{X(t)}" y1="170" x2="{X(t)}" y2="174" class="s"/><text x="{X(t)}" y="184" class="sm" text-anchor="middle">{t:g}</text>' for t in [i * step for i in range(int(xmax / step) + 1)])
    s += ''.join(f'<line x1="46" y1="{Yv(p)}" x2="50" y2="{Yv(p)}" class="s"/><text x="44" y="{Yv(p)+3}" class="sm" text-anchor="end">{p}</text>' for p in (0, 25, 50, 75, 100))
    s += f'<polyline points="{" ".join(f"{X(t):.1f},{Yv(100*0.5**(t/hl)):.1f}" for t in [xmax*i/120 for i in range(121)])}" stroke="#111" stroke-width="1.8" fill="none"/>'
    s += '<text x="178" y="198" class="sm" text-anchor="middle">Age in millions of years</text><text x="14" y="95" class="sm" transform="rotate(-90 14 95)" text-anchor="middle">% Radioactive Parent</text>'
    return svg(s, 320, 204, 60)

def oman_blank(given):
    """given: dict slot->text to print; others blank. slots: C, B3 (top), B2, B1, A2 (top), A1"""
    s = ''
    rows = [('C', 'Supersequence C', 30, 40), ('B3', '', 90, 26), ('B2', 'Supersequence B', 116, 14), ('B1', '', 130, 26), ('A2', 'Supersequence A', 190, 30), ('A1', '', 220, 26)]
    fills = {'C': '#bbb', 'B3': '#333', 'B2': '#111', 'B1': '#666', 'A2': '#888', 'A1': '#555'}
    for k, lab, y, h in rows:
        s += f'<rect x="150" y="{y}" width="40" height="{h}" fill="{fills[k]}" stroke="#111"/>'
        if lab: s += f'<text x="140" y="{y + (h if k=="C" else 0) / 2 + 4 if k=="C" else y+4}" class="tb" text-anchor="end">{lab}</text>'
        txt = given.get(k)
        s += f'<text x="200" y="{y+h/2+4}" class="{"tb" if txt else "t"}">{txt if txt else "______________________"}</text>'
    return svg(s, 400, 252, 70)

def fold2d(tight, ax):
    """profile of an antiform built from a round hinge + straight limbs. tight: open/tight/isoclinal ; ax: up/inc/ov/rec"""
    phi = {'open': 100, 'tight': 28, 'isoclinal': 0}[tight]
    al = math.radians(phi / 2); th = math.pi / 2 - al
    sh = {'up': 0, 'inc': 0.5, 'ov': 1.25, 'rec': 0}[ax]
    def curve(r, L=110):
        pts = []
        for i in range(31):  # left limb (bottom→tangent point)
            t = 1 - i / 30; px, py = -r * math.sin(th), r - r * math.cos(th)
            pts.append((px - math.sin(al) * L * t, py + math.cos(al) * L * t))
        for i in range(41):
            a = -th + 2 * th * i / 40; pts.append((r * math.sin(a), r - r * math.cos(a)))
        for i in range(31):
            t = i / 30; px, py = r * math.sin(th), r - r * math.cos(th)
            pts.append((px + math.sin(al) * L * t, py + math.cos(al) * L * t))
        return pts
    def raw(x, y):
        if ax == 'rec': return -y, x
        return x - sh * y, y
    curves = [[raw(x, y + (18 - r)) for x, y in curve(r)] for r in (18, 31, 44)]
    xs = [p[0] for c in curves for p in c]; ys = [p[1] for c in curves for p in c]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    k = min(216 / (x1 - x0), 126 / (y1 - y0))
    tr = lambda p: (22 + (p[0] - x0) * k + (216 - (x1 - x0) * k) / 2, 22 + (p[1] - y0) * k + (126 - (y1 - y0) * k) / 2)
    s = ''
    for c in curves:
        s += '<polyline points="' + ' '.join('%.1f,%.1f' % tr(p) for p in c) + '" stroke="#111" stroke-width="1.8" fill="none"/>'
    p1, p2 = tr(raw(0, -60)), tr(raw(0, 200))
    s += f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="#111" stroke-dasharray="5 3"/>'
    s += '<clipPath id="fb"><rect x="2" y="2" width="256" height="166"/></clipPath>'
    s = f'<g clip-path="url(#fb)">{s}</g><rect x="2" y="2" width="256" height="166" class="s"/>'
    return svg(s, 260, 170, 40)
