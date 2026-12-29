'use client';
import { useEffect, useState } from 'react';
import { useSearchParams } from 'next/navigation';
import QuestionCard, { TYPE_LABEL } from '@/components/QuestionCard';
const MODES = [['adaptive', 'تكيّفي (موصى به)'], ['review', 'المراجعات المستحقة'], ['mistakes', 'أخطائي فقط'], ['new', 'أسئلة جديدة']];
export default function Practice({ topics }: { topics: { n: number; ar: string }[] }) {
  const sp = useSearchParams();
  const [sel, setSel] = useState<number[]>(sp.get('topics')?.split(',').map(Number) || []);
  const [types, setTypes] = useState<string[]>([]); const [mode, setMode] = useState(sp.get('mode') || 'adaptive'); const [count, setCount] = useState(15);
  const [qs, setQs] = useState<any[] | null>(null); const [i, setI] = useState(0); const [score, setScore] = useState(0);
  const start = async () => { const res = await fetch('/api/select', { method: 'POST', body: JSON.stringify({ topics: sel, types, count, mode }) }); if (res.status === 401) { location.href = '/login'; return; } setQs(await res.json()); setI(0); setScore(0); };
  useEffect(() => { if (sp.get('topics') || sp.get('mode')) start(); }, []); // eslint-disable-line
  const tog = <T,>(a: T[], v: T) => a.includes(v) ? a.filter(x => x !== v) : [...a, v];
  if (qs) {
    if (!qs.length) return <div className="rounded-2xl border border-line bg-card p-6 text-center"><p>لا توجد أسئلة بهذه الإعدادات الآن{mode === 'review' ? ' — لا مراجعات مستحقة 👏' : ''}.</p><button onClick={() => setQs(null)} className="mt-4 rounded-xl bg-brand px-4 py-2 text-white">تغيير الإعدادات</button></div>;
    if (i >= qs.length) return <div className="rounded-2xl border border-line bg-card p-6 text-center"><h2 className="text-xl font-bold">انتهت الجلسة</h2><p className="mt-2 text-3xl font-bold text-brand">{score} / {qs.length}</p><p className="mt-1 text-sm text-muted">كل إجاباتك محفوظة في قاعدة البيانات، وجدول المراجعة تحدّث.</p>
      <div className="mt-4 flex justify-center gap-2"><button onClick={start} className="rounded-xl bg-brand px-4 py-2 text-white">جلسة جديدة</button><button onClick={() => setQs(null)} className="rounded-xl border border-line px-4 py-2">الإعدادات</button></div></div>;
    return <div className="space-y-3"><div className="flex items-center justify-between text-sm text-muted"><span>سؤال {i + 1} من {qs.length}</span><span>صحيح: {score}</span></div>
      <div className="h-1.5 rounded-full bg-line"><div className="h-full rounded-full bg-brand" style={{ width: `${(i / qs.length) * 100}%` }} /></div>
      {qs[i].followup && <p className="rounded-xl bg-amber-soft p-2 text-sm text-amber">إعادة اختبار فورية: نفس المفهوم بصيغة مختلفة.</p>}
      <QuestionCard key={qs[i].id} q={qs[i]} mode={mode} onDone={async r => { setScore(s => s + (r.correct ? 1 : 0));
        if (!r.correct && !qs[i].followup) { const f = await fetch('/api/followup', { method: 'POST', body: JSON.stringify({ qid: qs[i].id, exclude: qs.map(x => x.id) }) }).then(x => x.json()).catch(() => null);
          if (f) setQs(list => [...list!.slice(0, i + 1), { ...f, followup: true }, ...list!.slice(i + 1)]); }
        setTimeout(() => setI(x => x + 1), 900); }} /></div>;
  }
  return (<div className="space-y-5"><div><h1 className="text-2xl font-bold">تدريب</h1><p className="text-sm text-muted">اختر المواضيع والأنواع، أو اترك الكل فارغًا لجلسة مختلطة. المحرّك يقدّم الأضعف والمستحق أولًا.</p></div>
    <fieldset className="rounded-2xl border border-line bg-card p-4"><legend className="px-1 font-semibold">الوضع</legend><div className="grid gap-2 sm:grid-cols-4">{MODES.map(([k, v]) => <button key={k} type="button" onClick={() => setMode(k)} className={`rounded-xl border px-3 py-2 text-sm ${mode === k ? 'border-brand bg-brand-soft font-semibold' : 'border-line'}`}>{v}</button>)}</div></fieldset>
    <fieldset className="rounded-2xl border border-line bg-card p-4"><legend className="px-1 font-semibold">المواضيع {sel.length ? `(${sel.length})` : '(الكل)'}</legend><div className="flex flex-wrap gap-2">{topics.map(t => <button key={t.n} type="button" onClick={() => setSel(tog(sel, t.n))} className={`rounded-full border px-3 py-1 text-sm ${sel.includes(t.n) ? 'border-brand bg-brand text-white' : 'border-line'}`}>{t.n} · {t.ar}</button>)}</div></fieldset>
    <fieldset className="rounded-2xl border border-line bg-card p-4"><legend className="px-1 font-semibold">أنواع الأسئلة {types.length ? '' : '(الكل)'}</legend><div className="flex flex-wrap gap-2">{Object.entries(TYPE_LABEL).map(([k, v]) => <button key={k} type="button" onClick={() => setTypes(tog(types, k))} className={`rounded-full border px-3 py-1 text-sm ${types.includes(k) ? 'border-brand bg-brand text-white' : 'border-line'}`}>{v}</button>)}</div></fieldset>
    <label className="flex items-center gap-3 rounded-2xl border border-line bg-card p-4"><span className="font-semibold">عدد الأسئلة</span><input type="range" min={5} max={50} step={5} value={count} onChange={e => setCount(+e.target.value)} className="flex-1 accent-[#0f5c5c]" /><b className="w-8">{count}</b></label>
    <button onClick={start} className="w-full rounded-xl bg-brand py-3.5 font-semibold text-white">ابدأ الجلسة</button></div>);
}
