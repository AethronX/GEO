# Builds 12_PRACTICE_FINAL_{1,2,3}.pdf (+ _KEY): same layout as the past written final (Q1–Q10, 138 points).
import sys, json, pathlib, subprocess, html
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_pack as bp, mockfigs as F, mocks3
e = html.escape
FAM = {f['id']: f for f in json.load(open(bp.OUT / 'question_families.json'))}
NV = {k for k, f in FAM.items() if str(f['verify']) == 'True'}
CSS = '''@page{size:A4;margin:16mm 17mm 16mm}body{font-family:"Liberation Serif","Times New Roman",serif;font-size:12.2px;color:#111;line-height:1.38}
.hd{border:1.5px solid #111;padding:6px 10px;margin-bottom:10px}.hd b{font-size:14px}.hd table{width:100%;margin-top:6px;border-collapse:collapse}.hd td{padding:2px 0}
h2{font-size:13.5px;margin:12px 0 6px}h2 u{font-weight:bold}.pb{break-before:page}ol{margin:0;padding-left:22px}li{margin:0 0 5px;break-inside:avoid}
.tf li{list-style:none;position:relative;margin-left:0}.tf .bx{display:inline-block;width:20px;height:15px;border:1px solid #111;margin-right:8px;vertical-align:-3px}
.op{display:grid;grid-template-columns:1fr 1fr;column-gap:16px;margin:2px 0 0 4px}.q{break-inside:avoid;margin:0 0 7px}
table.t{border-collapse:collapse;width:100%;margin:6px 0 10px}table.t th{border-bottom:1.5px solid #111;text-decoration:underline;padding:4px;text-align:left}table.t td{border-bottom:1px solid #111;height:30px;padding:3px 6px}
table.t td+td{border-left:1px solid #111}.ln{border-bottom:1px dashed #555;height:22px}.blk{break-inside:avoid}.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.mt td{padding:3px 4px;vertical-align:top}.mt .bx{display:inline-block;width:20px;height:15px;border:1px solid #111;margin-right:6px;vertical-align:-3px}.box{border:1px solid #111;height:52mm;margin-top:6px}
.end{text-align:center;font-weight:bold;margin-top:18px}.foot{font-size:9.5px;color:#444;text-align:center;margin-top:8px}'''
def lines(n): return ''.join('<div class="ln"></div>' for _ in range(n))
def fig(spec):
    k, v = spec
    return {'volcano': lambda: F.volcano(v), 'roadcut': lambda: F.roadcut(v), 'offset': F.offset_map, 'cartoon': lambda: F.cartoon(v)}[k]()
def table(head, rows, key=False):
    h = ''.join(f'<th>{e(c)}</th>' for c in head)
    b = ''.join('<tr>' + ''.join(f'<td>{"<b>" + e(c) + "</b>" if key and not g else (e(c) if g else "")}</td>' for c, g in r) + '</tr>' for r in rows)
    return f'<table class="t"><tr>{h}</tr>{b}</table>'

def exam(n, E):
    B = [f'<div class="hd"><b>ERSC 2101 — Introduction to Geology I · Practice Final Exam {n} of 3</b><br>Total: 138 points · Time: 2 hours'
         '<table><tr><td>Name: ______________________________</td><td>ID: ________________</td><td>Section: ______</td></tr></table></div>']
    B.append('<h2>Q1. Put T for true answers or F for false: (16 Points)</h2><ol class="tf">' + ''.join(f'<li><span class="bx"></span>{i}. {e(s)}</li>' for i, (s, _, _) in enumerate(E['tf'], 1)) + '</ol>')
    B.append('<h2 class="pb">Q2. Fill in the Blanks: (17 Points)</h2><ol>' + ''.join(f'<li>{e(s)}</li>' for s, _, _ in E['fill']) + '</ol>')
    Q = []
    for i, (s, o, a, fid, fg) in enumerate(E['mcq'], 1):
        Q.append(f'<div class="q">{i}. {e(s)}' + (fig(fg) if fg else '') + '<div class="op">' + ''.join(f'<div>{"abcde"[j]}. {e(x)}</div>' for j, x in enumerate(o)) + '</div></div>')
    B.append('<h2 class="pb">Q3. Select the <u>BEST</u> answer: (26 Points)</h2>' + ''.join(Q))
    A, Bt, C = E['q4']['A'], E['q4']['B'], E['q4']['C']
    B.append('<h2 class="pb">Q4. Short Questions: (23 Points)</h2>'
             f'<div class="blk">4.A) Complete the following table with the names of each of the magma types and the MOST COMMON igneous rocks they produce. (9 points){table(A[0], A[1])}</div>'
             f'<div class="blk">4.B) Complete the table below indicating grain size, sediment name, and the common clastic sedimentary rock types derived from each. (8 points){table(Bt[0], Bt[1])}</div>'
             f'<div class="blk">4.C) Arrange the following minerals according to their hardness. (6 Points)<br><b>{", ".join(C[0])}</b>'
             '<div style="display:flex;justify-content:space-between;margin-top:14px"><span>Hardest</span><span>Softest</span></div>' + lines(1) + f'<br>{e(C[2])}' + lines(2) + '</div>')
    q5 = E['q5']; H, D, nw = q5['A'][:3]
    B.append('<h2>Q5: Study the following diagrams and answer the questions (11 points)</h2>'
             f'<div class="blk">5.A) Determine the amplitude ____________ and wavelength ____________ of the folds below (2 points):{F.sine(H, D, nw)}</div>'
             '<div class="blk">5.B) Describe the 2 folds below based on their axial plane dip and interlimb angle (3 points). (The dashed line is the axial plane.)<div class="two">'
             + ''.join(f'<div>{F.fold2d(*k)}{lines(2)}</div>' for k, _ in q5['B']) + '</div></div>'
             '<div class="blk">5.C) Label the structural elements marked by letters on the sketches, determine the type of structure and the nature of forces in each case. In which type of plate boundaries do you expect to find these structures? (6 points)<div class="two">'
             + ''.join(f'<div>{F.fault_xs(k, L)}{L[0]}: __________ {L[1]}: __________ {L[2]}: __________<br>Structure type: ____________________<br>Forces: ____________________<br>Plate boundaries: ________________</div>' for k, L, _ in q5['C']) + '</div></div>')
    B.append('<div class="blk"><h2>Q6. Complete the diagram below by filling in the blanks. This is a graph of P and S wave velocities against depth in the Earth (7 Points)</h2>' + F.ps_graph() + '</div>')
    q7 = E['q7']
    B.append('<h2 class="pb">Q7. Geological time:</h2><b>The sketch below represents a geological cross section, examine it carefully and answer the following questions. (6 points)</b>' + F.xsec(q7['spec'])
             + f'<div class="q">7.a. {e(q7["a"][0])}<br>&nbsp;&nbsp;a. older than ________ million years.<br>&nbsp;&nbsp;b. younger than ________ million years.</div>'
             + f'<div class="q">7.b. {e(q7["b"][0])}<br>&nbsp;&nbsp;a. older than ________ million years.<br>&nbsp;&nbsp;b. younger than ________ million years.</div>'
             + f'<div class="q">7.c. {e(q7["c"][0])}<br>' + ''.join(f'&nbsp;&nbsp;{"abcd"[j]}. {e(x)}<br>' for j, x in enumerate(q7['c'][1])) + '</div>'
             + f'<div class="q">7.d. {e(q7["d"][0])} ______________________________</div>')
    a8, b8, _ = E['q8']
    B.append('<div class="blk"><h2>Q8. Place terms from list B next to their counterpart in List A: (8 points)</h2><table class="mt" style="width:100%"><tr><td><b><u>A</u></b></td><td><b><u>B</u></b></td></tr>'
             + ''.join(f'<tr><td><span class="bx"></span>{i+1}. {e(x)}</td><td>{"abcdefgh"[i]}. {e(y)}</td></tr>' for i, (x, y) in enumerate(zip(a8, b8))) + '</table></div>')
    q9 = E['q9']; kind = q9['B'][0]
    f9 = {'solar': F.solar_blank, 'rock': F.rockcycle_blank, 'quake': F.quake_blank}[kind]()
    hl, xm, st = q9['C'][:3]
    B.append(f'<h2 class="pb">Q9. Thinking Questions (14 Points)</h2><div class="blk">9.A) {e(q9["A"][0])} (4 Points).{lines(4)}</div>'
             f'<div class="blk">9.B) {e(q9["B"][1])} (6 points){f9}{lines(2 if kind != "solar" else 3)}</div>'
             f'<div class="blk">9.C) Use the following graph to answer the following questions. (4 Points){F.decay(hl, xm, st)}1. {e(q9["C"][3])}{lines(1)}2. {e(q9["C"][5])}{lines(2)}</div>')
    q10 = E['q10']
    B.append(f'<div class="blk"><h2>Q10. Tectono-stratigraphic Sequence of Oman (10 points)</h2>10.A) Fill in the blanks (4 points):{F.oman_blank(q10["given"])}</div>'
             f'<div class="q">10.B) {e(q10["B"][0])} (2 points){lines(1)}</div><div class="q">10.C) {e(q10["C"][0])} (2 points){lines(2)}</div>'
             '<div class="blk">10.D) Pillow lava is good indicator for the right way up. Draw a diagram to explain this statement. (2 points)<div class="box"></div></div>'
             '<div class="end">"End"</div><div class="foot">Practice exam written in the format of the past written final. Not a prediction of the real exam.</div>')
    doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Practice Final {n}</title><style>{CSS}</style></head><body>{"".join(B)}</body></html>'
    h = bp.TMP / f'pf{n}.html'; h.write_text(doc, encoding='utf-8')
    subprocess.run(['node', str(bp.ROOT / 'platform/scripts/pdf_render.js'), str(h), str(bp.OUT / f'12_PRACTICE_FINAL_{n}.pdf'), '0'], check=True, cwd=str(bp.ROOT / 'platform'))

def key(n, E):
    def ref(fid): return f' <span class="pg">{fid}</span>'
    L = lambda s: f'<div dir="ltr" style="text-align:left">{s}</div>'
    K = [f'<div class="cover"><h1>مفتاح الاختبار التجريبي {n} من 3</h1><div class="sub">لا تفتحه إلا بعد ما تخلص الاختبار كاملًا. بجانب كل إجابة رقم عائلة السؤال، وشرحها في الملف 03 أو 08.</div>'
         '<table><tr><th>السؤال</th><th>الدرجة</th></tr>' + ''.join(f'<tr><td class="en">{q}</td><td>{p}</td></tr>' for q, p in [('Q1 T/F', 16), ('Q2 Fill', 17), ('Q3 MCQ', 26), ('Q4 Tables + hardness', 23), ('Q5 Folds & faults', 11), ('Q6 P/S graph', 7), ('Q7 Cross-section', 6), ('Q8 Matching', 8), ('Q9 Thinking', 14), ('Q10 Oman', 10), ('Total', 138)]) + '</table>'
         '<div class="ok"><b>كيف تقرأ نتيجتك:</b> 117 فأكثر (85%) = على الطريق لـ A · من 97 إلى 116 = راجع أخطاءك في ملف 08 · أقل من 97 = ركّز على بنود 🔴 في ملف 08.</div></div>']
    K.append('<h2 dir="ltr" style="text-align:left">Q1</h2>' + L('<ol>' + ''.join(f'<li><b>{a}</b>{ref(f)}</li>' for _, a, f in E['tf']) + '</ol>'))
    K.append('<h2 dir="ltr" style="text-align:left">Q2</h2>' + L('<ol>' + ''.join(f'<li><b>{e(a)}</b>{ref(f)}</li>' for _, a, f in E['fill']) + '</ol>'))
    K.append('<h2 dir="ltr" style="text-align:left">Q3</h2>' + L('<ol>' + ''.join(f'<li><b>{a}</b> — {e(o["abcde".index(a)])}{ref(f)}</li>' for _, o, a, f, _ in E['mcq']) + '</ol>'))
    A, Bt, C = E['q4']['A'], E['q4']['B'], E['q4']['C']
    K.append('<h2 dir="ltr" style="text-align:left">Q4</h2>' + L('4.A (1 point per cell)' + table(A[0], A[1], True) + '4.B (8 cells)' + table(Bt[0], Bt[1], True)
             + f'4.C <b>{e(C[1])}</b> (hardest → softest) · {e(C[3])} <span class="pg">T6-07 · T9-02 · T7-02</span>'))
    q5 = E['q5']
    K.append('<h2 dir="ltr" style="text-align:left">Q5</h2>' + L(f'5.A amplitude = <b>{q5["A"][3]}</b> (half of the crest-to-trough height) · wavelength = <b>{q5["A"][4]}</b> (crest to crest) <span class="pg">T4-13</span>'
             + '<br>5.B ' + ' · '.join(f'({i}) <b>{e(t)}</b>' for i, (_, t) in enumerate(q5['B'], 1)) + ' <span class="tag nv">NEEDS VERIFICATION</span> (the exact wording the doctor expects)'
             + '<br>5.C ' + '<br>'.join(f'<b>{e(t)}</b>' for _, _, t in q5['C']) + ' <span class="pg">T4-01 · T4-12</span>'))
    K.append('<h2 dir="ltr" style="text-align:left">Q6</h2>' + L('(1) <b>Lithosphere</b> · (2) <b>Asthenosphere</b> (low-velocity zone) · (3) <b>Mantle</b> · (4) <b>Outer core</b> (liquid: S-waves stop at 2900 km) · (5) <b>Inner core</b> (solid: P speeds up at 5150 km) · (6) <b>P</b> waves (faster curve) · (7) <b>S</b> waves <span class="pg">T5-12</span>'))
    q7 = E['q7']
    K.append('<h2 dir="ltr" style="text-align:left">Q7</h2>' + L(f'7.a <b>{e(q7["a"][1])}</b><br>7.b <b>{e(q7["b"][1])}</b><br>7.c <b>{q7["c"][2]}</b> — {e(q7["c"][1]["abcd".index(q7["c"][2])])}<br>7.d <b>{e(q7["d"][1])}</b>'
             '<br><span class="small">Rules: a dike is younger than every layer it cuts; a layer above an erosion surface is younger than everything the surface cuts; a layer below a dated lava flow is older than the lava.</span> <span class="pg">T12-05 · T12-06</span>'))
    a8, b8, k8 = E['q8']
    K.append('<h2 dir="ltr" style="text-align:left">Q8</h2>' + L('<ol>' + ''.join(f'<li>{e(x)} → <b>{k}</b>. {e(b8["abcdefgh".index(k)])}</li>' for x, k in zip(a8, k8)) + '</ol>'))
    q9 = E['q9']
    K.append('<h2 dir="ltr" style="text-align:left">Q9</h2>' + L(f'9.A <b>{e(q9["A"][1])}</b>{ref(q9["A"][2])}<br>9.B <b>{e(q9["B"][2])}</b><br>9.C 1. <b>{e(q9["C"][4])}</b> · 2. <b>{e(q9["C"][6])}</b> <span class="pg">T13-01 · T13-02</span>'))
    q10 = E['q10']
    K.append('<h2 dir="ltr" style="text-align:left">Q10</h2>' + L(f'10.A <b>{e(q10["A"])}</b> <span class="pg">✓ lecture slides 7 &amp; 43</span><br>10.B <b>{e(q10["B"][1])}</b>' + (' <span class="tag nv">NEEDS VERIFICATION</span>' if q10['B'][2] else '')
             + f'<br>10.C <b>{e(q10["C"][1])}</b> <span class="pg">T14-04</span><br>10.D Draw pillows with <b>rounded convex tops</b> and <b>pointed (cusp) bases</b> that sag into the gaps between the pillows below, and an arrow “UP”. <span class="pg">T14-05</span>'))
    K.append('<div class="note">⚠️ <b>NEEDS VERIFICATION</b> = لم أتأكد منها من محاضرات الدكتورة (الصيغة الدقيقة لوصف الطيات). أسماء سلاسل عُمان تحققت منها من محاضرة Geology of Oman. راجعها من ملاحظاتك قبل الاختبار.</div>')
    bp.render(f'12_PRACTICE_FINAL_{n}_KEY', ''.join(K), f'Practice Final {n} — Key')

if __name__ == '__main__':
    for n, E in enumerate(mocks3.EXAMS, 1):
        exam(n, E); key(n, E)
