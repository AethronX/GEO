'use client';
import { useEffect, useState } from 'react';
import { useSearchParams } from 'next/navigation';
import QuestionCard, { TYPE_LABEL } from '@/components/QuestionCard';
type Ans = { given: any };
export default function Exam({ topics }: { topics: { n: number; ar: string }[] }) {
  const sp = useSearchParams();
  const [minutes, setMinutes] = useState(60); const [count, setCount] = useState(40); const [sel, setSel] = useState<number[]>(sp.get('topics')?.split(',').map(Number) || []);
  const [exam, setExam] = useState<any>(null); const [i, setI] = useState(0); const [ans, setAns] = useState<Record<string, Ans>>({}); const [left, setLeft] = useState(0);
  const [results, setResults] = useState<any[] | null>(null); const [selfOk, setSelfOk] = useState<Record<string, boolean>>({}); const [saved, setSaved] = useState(false);
  useEffect(() => { if (!exam || results) return; const t = setInterval(() => { const l = Math.max(0, exam.end - Date.now()); setLeft(l); if (!l) finish(); }, 1000); return () => clearInterval(t); }); // eslint-disable-line
  async function start() { const r = await fetch('/api/exam', { method: 'POST', body: JSON.stringify({ action: 'start', minutes, count, topics: sel }) }).then(r => r.json()); setExam({ ...r, end: Date.now() + minutes * 60000 }); setLeft(minutes * 60000); setI(0); setAns({}); setResults(null); setSaved(false); }
  async function finish() { if (results) return; const res = await Promise.all(exam.questions.map(async (q: any) => { const a = ans[q.id]; const r = await fetch('/api/check', { method: 'POST', body: JSON.stringify({ qid: q.id, given: a?.given ?? '' }) }).then(r => r.json()); return { q, given: a?.given, answered: !!a, ...r }; })); setResults(res); }
  async function save() {
    let score = 0;
    for (const r of results!) { const correct = r.correct === null ? !!selfOk[r.q.id] : !!r.correct; score += correct ? 1 : 0;
      if (r.answered) await fetch('/api/attempt', { method: 'POST', body: JSON.stringify({ qid: r.q.id, given: r.given, selfCorrect: correct, mode: 'exam', examId: exam.id, confidence: 2, error: correct ? null : 'unclassified' }) }); }
    await fetch('/api/exam', { method: 'POST', body: JSON.stringify({ action: 'finish', id: exam.id, score: Math.round(100 * score / results!.length) }) }); setSaved(true);
  }
  if (results) {
    const auto = results.filter(r => r.correct !== null); const self = results.filter(r => r.correct === null);
    const score = auto.filter(r => r.correct).length + self.filter(r => selfOk[r.q.id]).length;
    const byT: Record<number, [number, number]> = {}; const byType: Record<string, [number, number]> = {};
    results.forEach(r => { const ok = r.correct === null ? selfOk[r.q.id] : r.correct; (byT[r.q.topic] ||= [0, 0])[1]++; if (ok) byT[r.q.topic][0]++; (byType[r.q.type] ||= [0, 0])[1]++; if (ok) byType[r.q.type][0]++; });
    return (<div className="space-y-4"><h1 className="text-2xl font-bold">نتيجة الاختبار</h1>
      <div className="rounded-2xl border border-line bg-card p-5 text-center"><b className="text-4xl text-brand">{Math.round(100 * score / results.length)}%</b><p className="text-sm text-muted">{score} / {results.length} · أسئلة بلا إجابة: {results.filter(r => !r.answered).length}</p></div>
      {self.length > 0 && <div className="rounded-2xl border border-amber bg-amber-soft p-4 text-sm">قيّم {self.length} سؤال رسم/إجابة قصيرة بالمعايير أدناه، ثم احفظ النتيجة.</div>}
      <div className="grid gap-4 md:grid-cols-2"><div className="rounded-2xl border border-line bg-card p-4"><h2 className="mb-2 font-bold">حسب الموضوع</h2>{Object.entries(byT).map(([t, [c, n]]) => <div key={t} className="flex justify-between text-sm"><span>Topic {t}</span><span>{c}/{n}</span></div>)}</div>
        <div className="rounded-2xl border border-line bg-card p-4"><h2 className="mb-2 font-bold">حسب النوع</h2>{Object.entries(byType).map(([t, [c, n]]) => <div key={t} className="flex justify-between text-sm"><span>{TYPE_LABEL[t]}</span><span>{c}/{n}</span></div>)}</div></div>
      <ol className="space-y-3">{results.map((r, k) => <li key={r.q.id} className={`rounded-2xl border bg-card p-4 ${r.correct === null ? 'border-amber' : r.correct ? 'border-ok' : 'border-bad'}`}>
        <p className="ltr font-medium">{k + 1}. {r.q.q}</p>
        <p className="ltr mt-1 text-sm"><span className="text-muted">Your answer:</span> {r.q.type === 'draw' ? '[drawing]' : Array.isArray(r.given) ? r.given.join(' · ') : String(r.given ?? '—')}</p>
        <p className="ltr text-sm"><span className="text-muted">Correct:</span> {r.pairs ? r.pairs.map((p: string[]) => p.join(' → ')).join(' · ') : r.markers ? r.markers.map((m: string, j: number) => `${j + 1}=${m}`).join(' · ') : r.answer}</p>
        {r.why && <p className="ltr text-sm text-muted">{r.why}</p>}
        {r.rubric && <div className="mt-2"><p className="text-xs text-muted">المعايير:</p><ul className="ltr list-disc ps-5 text-sm">{r.rubric.map((x: string) => <li key={x}>{x}</li>)}</ul>
          <label className="mt-2 flex items-center gap-2 text-sm"><input type="checkbox" checked={!!selfOk[r.q.id]} onChange={e => setSelfOk({ ...selfOk, [r.q.id]: e.target.checked })} disabled={saved} />حققت 75% من المعايير على الأقل</label></div>}</li>)}</ol>
      <button disabled={saved} onClick={save} className="w-full rounded-xl bg-brand py-3 font-semibold text-white disabled:opacity-50">{saved ? 'تم حفظ النتيجة في قاعدة البيانات ✓' : 'احفظ النتيجة وحدّث المراجعة'}</button>
      <button onClick={() => { setExam(null); setResults(null); }} className="w-full rounded-xl border border-line py-3">اختبار جديد</button></div>);
  }
  if (exam) { const q = exam.questions[i]; const mm = Math.floor(left / 60000), ss = Math.floor(left / 1000) % 60;
    return (<div className="space-y-3"><div className="sticky top-16 z-10 flex items-center justify-between rounded-xl bg-ink px-4 py-2 text-white"><span>سؤال {i + 1}/{exam.questions.length} · أجبت {Object.keys(ans).length}</span><b className={`ltr ${left < 300000 ? 'text-amber' : ''}`}>{mm}:{String(ss).padStart(2, '0')}</b></div>
      <div className="flex flex-wrap gap-1">{exam.questions.map((x: any, j: number) => <button key={x.id} onClick={() => setI(j)} className={`h-7 w-7 rounded text-xs ${j === i ? 'bg-brand text-white' : ans[x.id] ? 'bg-brand-soft text-brand' : 'bg-line'}`}>{j + 1}</button>)}</div>
      {ans[q.id] ? <div className="rounded-2xl border border-line bg-card p-5"><p className="ltr font-medium">{q.q}</p><p className="mt-2 text-sm text-ok">تم اعتماد إجابتك.</p><button className="mt-2 text-sm underline" onClick={() => { const a = { ...ans }; delete a[q.id]; setAns(a); }}>تعديل الإجابة</button></div>
        : <QuestionCard key={q.id} q={q} exam onDone={r => { setAns(a => ({ ...a, [q.id]: { given: r.given } })); if (i < exam.questions.length - 1) setI(i + 1); }} />}
      <div className="flex gap-2"><button disabled={i === 0} onClick={() => setI(i - 1)} className="flex-1 rounded-xl border border-line py-2 disabled:opacity-40">→ السابق</button><button disabled={i === exam.questions.length - 1} onClick={() => setI(i + 1)} className="flex-1 rounded-xl border border-line py-2 disabled:opacity-40">التالي ←</button></div>
      <button onClick={() => confirm('تسليم الاختبار الآن؟') && finish()} className="w-full rounded-xl bg-bad py-3 font-semibold text-white">تسليم الاختبار</button></div>);
  }
  return (<div className="space-y-5"><div><h1 className="text-2xl font-bold">محاكي الاختبار</h1><p className="text-sm text-muted">ورقة متوازنة بين المواضيع وتشمل الأنواع السبعة. لا تظهر الإجابات إلا بعد التسليم. الأسئلة تدريبية ولا تتنبأ بالورقة الحقيقية.</p></div>
    <div className="grid gap-4 sm:grid-cols-2"><label className="rounded-2xl border border-line bg-card p-4"><span className="font-semibold">المدة: {minutes} دقيقة</span><input type="range" min={10} max={180} step={10} value={minutes} onChange={e => setMinutes(+e.target.value)} className="mt-2 w-full accent-[#0f5c5c]" /></label>
      <label className="rounded-2xl border border-line bg-card p-4"><span className="font-semibold">عدد الأسئلة: {count}</span><input type="range" min={10} max={100} step={5} value={count} onChange={e => setCount(+e.target.value)} className="mt-2 w-full accent-[#0f5c5c]" /></label></div>
    <fieldset className="rounded-2xl border border-line bg-card p-4"><legend className="px-1 font-semibold">المواضيع {sel.length ? '' : '(كل المقرر)'}</legend><div className="flex flex-wrap gap-2">{topics.map(t => <button key={t.n} type="button" onClick={() => setSel(sel.includes(t.n) ? sel.filter(x => x !== t.n) : [...sel, t.n])} className={`rounded-full border px-3 py-1 text-sm ${sel.includes(t.n) ? 'border-brand bg-brand text-white' : 'border-line'}`}>{t.n} · {t.ar}</button>)}</div></fieldset>
    <button onClick={start} className="w-full rounded-xl bg-brand py-3.5 font-semibold text-white">ابدأ الاختبار</button></div>);
}
