# Page -> exam-source map for the 260 uploaded past-paper pages (global page numbers g001..g260).
# Copies of the same paper (another student's scan) map to the SAME source, so repetition
# counts distinct exams, not duplicate scans.
SOURCES = {
 'FIN-W':    'Final exam — written paper (Q1–Q10, ~138 pts; year not shown)',
 'FIN-2020': 'Final Exam Spring 2020 — online (Moodle)',
 'ONL-A':    'Online quiz bank (Moodle; seen in Spring21 & SUM20 screenshots)',
 'ONL-B':    'Online exam with Arabic interface',
 'QZ2-SUM20':'ERSC2101 SUM20 Quiz 2 (2.5%) — online',
 'COLL':     'Typed collection of past MCQ + T/F (compiled from several tests)',
 'QZ-MCQ':   'Quiz — 10 MCQ (calcite, silicon atom, cleavage, gabbro…)',
 'QZ-2007':  'Section 10 Quiz #2 (18-07-2007)',
 'QZ1-ORIGIN':'Quiz 1 — Origin of the Earth',
 'QZ-FILL':  'Quiz — fill in the blanks',
 'QZ1-2004': 'Quiz #1 Summer 2004',
 'QZ2':      'Quiz 2 (T/F, complete, MCQ, list, draw)',
 'QZ-B':     'Quiz (T/F planets + MCQ plates)',
 'MID-A':    'Midterm test (T/F 20, Fill 15, MCQ 15, Essay 18)',
 'MID-B':    'Test — short classification questions',
 'MID-C':    'Written test (Fill 15, MCQ 20, Short 13, Drawings 6)',
 'MID-D':    'Test — T/F 20 points (folds, waves, minerals, plates)',
 'T1-2009':  'Test 1 Spring 2009 (MCQ, Fill, Matching)',
 'T2-1999':  'Test 2 — May 8 1999 (50 pts)',
 'PETM-2006':'Engineering Geology PETM3006 Exam 1 (2006) — related course',
}
def source_of(g):
    if 1 <= g <= 11 or 251 <= g <= 254: return 'FIN-W'
    if g == 12 or g in (174, 175): return 'QZ-MCQ'
    if 13 <= g <= 61 or 210 <= g <= 228 or 239 <= g <= 243 or 255 <= g <= 257: return 'ONL-A'
    if g in (62, 63) or 187 <= g <= 190 or g == 249: return 'T1-2009'
    if g in (64, 65) or g in (199, 200) or 206 <= g <= 209 or g == 245: return 'T2-1999'
    if 66 <= g <= 146 or g == 258: return 'FIN-2020'
    if 147 <= g <= 161 or g == 244: return 'COLL'
    if 162 <= g <= 172: return 'ONL-B'
    if g == 173: return 'QZ-2007'
    if g in (176, 177, 250): return 'QZ1-ORIGIN'
    if g == 178: return 'QZ-FILL'
    if g == 179: return 'QZ1-2004'
    if g == 180: return 'QZ2'
    if 181 <= g <= 186: return 'MID-A'
    if g in (191, 248): return 'PETM-2006'
    if g == 192: return 'MID-B'
    if 193 <= g <= 198: return 'MID-C'
    if g in (201, 247): return 'MID-D'
    if 202 <= g <= 205 or g == 246: return 'QZ-B'
    if 229 <= g <= 238: return 'QZ2-SUM20'
    return None  # 259, 260 = textbook pages (no questions)
FINALS = {'FIN-W', 'FIN-2020'}
