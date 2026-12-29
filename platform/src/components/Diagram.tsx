// Schematic diagrams for labelling questions. Numbered markers i+1 correspond to question.markers[i].
const M = ({ x, y, n }: { x: number; y: number; n: number }) => (
  <g><circle cx={x} cy={y} r={11} fill="#0f5c5c" stroke="#fff" strokeWidth={2} /><text x={x} y={y + 4} textAnchor="middle" fontSize={12} fill="#fff" fontWeight={700}>{n}</text></g>);
const L = (x1: number, y1: number, x2: number, y2: number) => <line x1={x1} y1={y1} x2={x2} y2={y2} stroke="#1f2a2e" strokeWidth={1.2} strokeDasharray="3 2" />;

export default function Diagram({ id }: { id: string }) {
  const common = { viewBox: '0 0 360 220', className: 'w-full max-w-md mx-auto', role: 'img' as const, direction: 'ltr' as const };
  switch (id) {
    case 'earth-layers': return (<svg {...common} aria-label="Earth layers">
      <circle cx={130} cy={110} r={100} fill="#c9b99a" /><circle cx={130} cy={110} r={93} fill="#d98c4a" />
      <circle cx={130} cy={110} r={55} fill="#e9b949" /><circle cx={130} cy={110} r={24} fill="#f4dd8a" />
      {L(200, 40, 280, 40)}<M x={292} y={40} n={1} />{L(185, 90, 280, 85)}<M x={292} y={85} n={2} />
      {L(165, 120, 280, 130)}<M x={292} y={130} n={3} />{L(135, 110, 280, 175)}<M x={292} y={175} n={4} /></svg>);
    case 'composite-volcano': return (<svg {...common} aria-label="Composite volcano">
      <rect x={0} y={170} width={360} height={50} fill="#cdbfa5" />
      <polygon points="40,170 170,40 190,40 320,170" fill="#8a7a66" />
      <polyline points="70,145 175,55 290,145" fill="none" stroke="#5a4b3c" strokeWidth={6} />
      <polyline points="95,125 178,62 265,125" fill="none" stroke="#b8a88f" strokeWidth={6} />
      <rect x={175} y={45} width={10} height={140} fill="#d2452b" /><ellipse cx={180} cy={200} rx={60} ry={16} fill="#d2452b" />
      {L(180, 200, 300, 205)}<M x={315} y={205} n={1} />{L(183, 130, 300, 115)}<M x={315} y={112} n={2} />
      {L(180, 42, 250, 20)}<M x={262} y={18} n={3} />{L(115, 112, 40, 90)}<M x={28} y={88} n={4} />{L(90, 138, 40, 140)}<M x={28} y={140} n={5} /></svg>);
    case 'normal-fault': return (<svg {...common} aria-label="Normal fault">
      <polygon points="20,60 170,60 230,190 20,190" fill="#d9c7a7" /><polygon points="170,90 340,90 340,190 230,190" fill="#c4ad86" />
      <line x1={160} y1={50} x2={235} y2={200} stroke="#b4433a" strokeWidth={3} />
      {[100, 130, 160].map(y => <line key={y} x1={20} y1={y} x2={170 + (y - 60) * 0.46} y2={y} stroke="#8a7a66" />)}
      {[130, 160].map(y => <line key={y} x1={200 + (y - 90) * 0.3} y1={y} x2={340} y2={y} stroke="#8a7a66" />)}
      <path d="M280 110 l0 30 m-6 -8 l6 8 l6 -8" stroke="#1f2a2e" strokeWidth={2} fill="none" />
      {L(290, 150, 300, 40)}<M x={300} y={30} n={1} />{L(80, 150, 60, 30)}<M x={60} y={22} n={2} />{L(205, 140, 230, 30)}<M x={230} y={22} n={3} /></svg>);
    case 'anticline': return (<svg {...common} aria-label="Anticline">
      {[0, 1, 2, 3].map(i => <path key={i} d={`M20 ${190 - i * 25} Q180 ${40 - i * 25 + 20 * i} 340 ${190 - i * 25}`} fill="none" stroke={['#7a5c3e', '#a8865f', '#c9ab7d', '#e2cfa6'][i]} strokeWidth={18} />)}
      <line x1={180} y1={20} x2={180} y2={210} stroke="#b4433a" strokeDasharray="6 4" strokeWidth={2} />
      {L(70, 140, 40, 60)}<M x={34} y={52} n={1} />{L(180, 95, 250, 30)}<M x={262} y={26} n={2} />{L(180, 190, 260, 200)}<M x={274} y={202} n={3} />{L(180, 160, 100, 205)}<M x={88} y={206} n={4} /></svg>);
    case 'ophiolite': return (<svg {...common} aria-label="Ophiolite column">
      {[['#3f6b4a', 150, 60], ['#1f2a2e', 147, 3], ['#6d7f8a', 100, 47], ['#9aa7ad', 70, 30], ['#2e4e6b', 40, 30]].map(([c, y, h], i) => <rect key={i} x={110} y={y as number} width={110} height={h as number} fill={c as string} />)}
      <rect x={110} y={20} width={110} height={20} fill="#c9b27a" />
      {[[195, 1], [148, 2], [123, 3], [85, 4], [55, 5]].map(([y, n]) => <g key={n}>{L(220, y, 280, y)}<M x={292} y={y} n={n} /></g>)}</svg>);
    case 'subduction': return (<svg {...common} aria-label="Subduction zone">
      <rect x={0} y={60} width={360} height={30} fill="#9fc2d6" opacity={0.6} />
      <polygon points="0,90 170,90 330,210 230,210 150,110 0,110" fill="#5f6f7a" />
      <polygon points="190,60 360,40 360,140 230,140" fill="#c7b08a" />
      <polygon points="270,40 285,15 300,40" fill="#8a4b3a" />
      {L(60, 100, 50, 30)}<M x={46} y={22} n={1} />{L(185, 92, 175, 30)}<M x={170} y={22} n={2} />{L(320, 100, 330, 170)}<M x={330} y={182} n={3} />{L(285, 18, 240, 15)}<M x={228} y={14} n={4} /></svg>);
    default: return <p className="text-sm text-bad">Diagram not available.</p>;
  }
}
