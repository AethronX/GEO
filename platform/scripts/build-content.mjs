// Builds content/*.json from the repo's exam-prep sources (single source of truth).
import fs from 'node:fs';
const R = new URL('../../exam-prep/', import.meta.url).pathname;
const guide = fs.readFileSync(R + 'MASTER_STUDY_GUIDE.md', 'utf8');
const META = {
  1:{en:'Introduction to Geology & Origin of the Earth',ar:'مقدمة الجيولوجيا وأصل الأرض',sec:'1.1–1.6',lab:'Lab 01 Maps & Coordinates'},
  2:{en:'Continental Drift & Plate Tectonics',ar:'زحف القارات وتكتونية الصفائح',sec:'2.1–2.10',lab:'Lab 02 Topographic Maps'},
  3:{en:'Rock Cycle & Earth Internal Structure',ar:'دورة الصخور وتركيب الأرض الداخلي',sec:'1.6–1.7',lab:'Lab 03 Geological Maps (horizontal)'},
  4:{en:'Geological Structures',ar:'التراكيب الجيولوجية',sec:'11.1–11.7',lab:'Lab 04 Tilted beds'},
  5:{en:"Earthquakes and Earth's Interior",ar:'الزلازل وباطن الأرض',sec:'9.1–9.8',lab:'Lab 05 Earthquakes'},
  6:{en:'Minerals',ar:'المعادن',sec:'3.1–3.9',lab:'Lab 06 Mineral Identification'},
  7:{en:'Igneous Rocks',ar:'الصخور النارية',sec:'4.1–4.9',lab:'Lab 07 Igneous Rocks'},
  8:{en:'Volcanoes and other Igneous Activity',ar:'البراكين والنشاط الناري',sec:'4.6–5.9',lab:'—'},
  9:{en:'Sedimentary Rocks',ar:'الصخور الرسوبية',sec:'7.1–7.9',lab:'Lab 08 Sedimentary Rocks'},
  10:{en:'Metamorphic Rocks',ar:'الصخور المتحولة',sec:'8.1–8.6',lab:'Lab 09 Metamorphic Rocks'},
  12:{en:'Geological Time — Relative Dating',ar:'الزمن الجيولوجي — التأريخ النسبي',sec:'18.5–18.6',lab:'Lab 10 Dating'},
  13:{en:'Geological Time — Absolute Dating',ar:'الزمن الجيولوجي — التأريخ المطلق',sec:'18.1–18.4',lab:'Lab 10 Dating'},
  14:{en:'Geology of Oman',ar:'جيولوجيا عُمان',sec:'—',lab:'—'},
};
const SLIDES = {6:'Topic06_Minerals.pptx (81 slides)',7:'Topic08_Igneous_Rocks.pptx (39 slides)',9:'Topic_10_Sedimentary.pptx (54 slides)',10:'Topic11_Metamorphic.pptx (59 slides)'};
const STATUS = n => SLIDES[n] ? 'slides' : [12,13].includes(n) ? 'lab' : 'reference';
const PRIORITY = n => [8,14,12,13].includes(n) ? 1 : n<=5 ? 2 : 3;
// split guide into sections by "## Topic" / "### Topic"
const chunks = {};
const re = /^#{2,3} Topics? ([\d,–\- ]+)/gm; let m, marks=[];
while ((m = re.exec(guide))) marks.push({i:m.index, label:m[1]});
marks.forEach((k,j)=>{ const body = guide.slice(k.i, j+1<marks.length?marks[j+1].i:undefined);
  const nums = k.label.split(/[,\s]+/).filter(Boolean);
  if (nums.length===1 && !nums[0].includes('–')) chunks[+nums[0]] = (chunks[+nums[0]]||'') + body.replace(/^#{2,3} .*\n/,''); });
const topics = Object.entries(META).map(([n,v])=>{ n=+n; return {n, ...v, status:STATUS(n), slides:SLIDES[n]||null, priority:PRIORITY(n),
  lesson:(chunks[n]||'').replace(/\n---\s*$/,'').trim() }; });
const missing = topics.filter(t=>!t.lesson).map(t=>t.n); if (missing.length) { console.error('missing lessons', missing); process.exit(1); }
fs.writeFileSync('content/topics.json', JSON.stringify(topics,null,1));
const bank = JSON.parse(fs.readFileSync(R+'question-bank/questions.json','utf8')).filter(q=>!q.dup_of).map(q=>({...q, origin:'source'}));
const gen = JSON.parse(fs.readFileSync('content/generated.json','utf8')).map(q=>({...q, origin:'generated'}));
fs.writeFileSync('content/questions.json', JSON.stringify([...bank,...gen]));
console.log(topics.length,'topics ·', bank.length,'source +', gen.length,'generated questions');
