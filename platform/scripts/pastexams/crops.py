# Real crops of the original scans (no filters / no enhancement). Only cropping and, where the scan is sideways, a 90° rotation.
import sys
from PIL import Image
SRC = '/tmp/claude-0/s/547151505246/scratchpad/pastexams/img/g%03d.png'
OUT = str(__import__('pathlib').Path(__file__).resolve().parents[2] / 'exam-prep' / 'GEOLOGY_A_PLUS_STUDY_PACK' / 'crops')
CROPS = [  # (name, page, box fractions x0,y0,x1,y1, rotate, families, caption)
 ('c01', 4, (.06, .09, .99, .61), 0, ['T12-04'], 'Final (written) Q12 — dinosaur-bones cross-cutting sketch'),
 ('c02', 4, (.06, .61, .99, .995), 0, ['T8-02', 'T12-01', 'T13-03', 'T5-05'], 'Final (written) Q13–16 — aa lava, time order, beta decay, shadow zone'),
 ('c03', 5, (.10, .12, .99, .48), 0, ['T12-03', 'T4-02'], 'Final (written) Q17–18 — relative dating; Wilayat Nizwa road-cut fault'),
 ('c04', 5, (.10, .48, .99, .93), 0, ['T12-07', 'T6-02', 'T8-01', 'T9-03'], 'Final (written) Q19–22 — index fossils, NOT silicate, Mauna Loa profile, siliciclastic'),
 ('c05', 6, (.10, .10, .99, .40), 0, ['T7-04', 'T8-01', 'T10-05', 'T13-01'], 'Final (written) Q23–26 — porphyritic, Kilauea, agents, half-life'),
 ('c06', 6, (.10, .40, .99, .965), 0, ['T7-02', 'T9-02'], 'Final (written) Q4.A–B — magma-type table & grain-size table'),
 ('c07', 7, (.10, .10, .96, .80), 0, ['T6-07', 'T4-13'], 'Final (written) Q4.C hardness order; Q5.A–B folds amplitude/wavelength'),
 ('c08', 8, (.10, .12, .995, .95), 0, ['T4-13', 'T5-12'], 'Final (written) Q5.C fault blocks; Q6 P/S velocity–depth graph'),
 ('c09', 9, (.12, .13, .96, .645), 0, ['T12-05'], 'Final (written) Q7 — geological cross-section (70; 55; 25; 2 Ma)'),
 ('c10', 9, (.10, .64, .96, .91), 0, ['T2-10', 'T2-11', 'T2-17', 'T12-08'], 'Final (written) Q8 — matching list A/B'),
 ('c11', 10, (.12, .13, .995, .965), 0, ['T10-04', 'T1-04', 'T13-02'], 'Final (written) Q9 — foliation, solar-system diagram, decay curve'),
 ('c12', 11, (.12, .10, .995, .80), 0, ['T13-02', 'T14-01', 'T12-06', 'T14-04', 'T14-05'], 'Final (written) Q10 — Tectono-stratigraphic sequence of Oman'),
 ('c13', 35, (0, .10, 1, .80), 0, ['T2-06'], 'Online quiz — sea-floor spreading area calculation'),
 ('c14', 67, (0, .08, 1, .90), 0, ['T5-09'], 'Final 2020 (online) — Richter nomogram'),
 ('c15', 164, (0, 0, 1, .82), 0, ['T3-08', 'T2-03', 'T3-04'], 'Online exam (Arabic UI) — rock-cycle path B (graded)'),
 ('c16', 165, (0, 0, 1, .76), 0, ['T3-08', 'T4-02', 'T3-05', 'T5-04'], 'Online exam (Arabic UI) — rock-cycle path A, footwall block (graded)'),
 ('c17', 196, (.24, .03, .97, .985), 90, ['T3-08', 'T4-13'], 'Written test — complete the rock cycle; fold/fault photo (rotated upright)'),
 ('c18', 198, (.38, .0, .94, .995), 90, ['T4-12', 'T12-06'], 'Written test — draw & label 6 structures (rotated upright)'),
 ('c19', 180, (.10, .03, .99, .78), 0, ['T4-12', 'T12-03', 'T12-06', 'T2-10'], 'Quiz 2 — T/F, complete, MCQ, list, draw'),
 ('d01', 26, (0, .30, 1, .90), 0, ['T12-10'], 'Online exam — block diagram: which cross-cutting statements are correct'),
 ('d02', 170, (.46, .01, .98, .46), 0, ['T4-14'], 'Online exam (Arabic UI) — offset row of bamboo: type of fault (graded)'),
 ('d03', 172, (.44, .19, .96, .71), 0, ['T3-08'], 'Online exam (Arabic UI) — rock cycle path C (graded)'),
 ('d04', 197, (.12, .02, .60, .88), 90, ['T12-11', 'T4-07'], 'Midterm photo — listric fault; cross-section oldest/youngest (figure cut off; rotated upright)'),
 ('d05', 200, (.02, .02, .98, .98), 90, ['T5-13', 'T5-07'], 'Test 2 (1999) — earthquake parameters figure; S–P distance & origin time (rotated upright)'),
 ('d06', 204, (.02, .03, .32, .97), 90, ['T4-12'], 'Quiz — list three types of faults with diagrams (rotated upright)'),
]
if __name__ == '__main__':
    import os; os.makedirs(OUT, exist_ok=True)
    only = set(__import__('sys').argv[1:])
    for n, g, (a, b, c, d), rot, fams, cap in CROPS:
        if only and n not in only: continue
        im = Image.open(SRC % g); W, H = im.size
        im = im.crop((int(a * W), int(b * H), int(c * W), int(d * H)))
        if rot: im = im.rotate(rot, expand=True)
        im.save(f'{OUT}/{n}_g{g:03d}.png', optimize=True)
        print(n, g, im.size)
