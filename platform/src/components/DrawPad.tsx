'use client';
import { useEffect, useRef } from 'react';
export default function DrawPad({ onChange }: { onChange: (dataUrl: string) => void }) {
  const ref = useRef<HTMLCanvasElement>(null); const drawing = useRef(false);
  useEffect(() => { const c = ref.current!; const r = c.getBoundingClientRect(); c.width = r.width * 2; c.height = r.height * 2;
    const x = c.getContext('2d')!; x.scale(2, 2); x.lineWidth = 2.2; x.lineCap = 'round'; x.strokeStyle = '#1f2a2e'; x.fillStyle = '#fff'; x.fillRect(0, 0, r.width, r.height); }, []);
  const pos = (e: React.PointerEvent) => { const r = ref.current!.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  return (<div>
    <canvas ref={ref} className="h-64 w-full touch-none rounded-xl border border-line bg-white" aria-label="لوحة الرسم"
      onPointerDown={e => { drawing.current = true; const [a, b] = pos(e); const x = ref.current!.getContext('2d')!; x.beginPath(); x.moveTo(a, b); }}
      onPointerMove={e => { if (!drawing.current) return; const [a, b] = pos(e); const x = ref.current!.getContext('2d')!; x.lineTo(a, b); x.stroke(); }}
      onPointerUp={() => { drawing.current = false; onChange(ref.current!.toDataURL('image/png')); }} onPointerLeave={() => (drawing.current = false)} />
    <button type="button" className="mt-2 text-xs text-muted underline" onClick={() => { const c = ref.current!; const x = c.getContext('2d')!; x.fillRect(0, 0, c.width, c.height); onChange(''); }}>مسح الرسم</button>
    <p className="mt-1 text-xs text-muted">يمكنك أيضًا الرسم على الورق ثم التقييم الذاتي بالمعايير.</p>
  </div>);
}
