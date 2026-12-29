'use client';
import { useEffect, useRef, useState } from 'react';
import Diagram from './Diagram';
import DrawPad from './DrawPad';
import { Badge } from './ui';

export const TYPE_LABEL: Record<string, string> = { mcq: 'اختيار من متعدد', multi: 'اختيار متعدد الإجابات', tf: 'صح / خطأ', fill: 'إكمال فراغ', match: 'توصيل', label: 'تسمية على الرسم', draw: 'رسم', short: 'إجابة قصيرة' };
const ERR: [string, string][] = [['knowledge_gap', 'ما كنت أعرف المعلومة'], ['concept_confusion', 'خلطت بين مفهومين متشابهين'], ['misunderstanding', 'فهمت المفهوم غلط'], ['weak_memorization', 'حفظته غلط أو نسيته'], ['application_failure', 'عرفت المفهوم وما عرفت أطبقه'], ['diagram_interpretation', 'ما قرأت الرسم صح'], ['misread_question', 'قرأت السؤال غلط'], ['careless', 'سهو'], ['uncertain', 'خمّنت']];
const L = 'abcde';
export type PQ = any;

export default function QuestionCard({ q, mode = 'practice', examId, exam = false, onDone }: { q: PQ; mode?: string; examId?: string; exam?: boolean; onDone: (r: { correct: boolean; given: any; qid?: string }) => void }) {
  const [given, setGiven] = useState<any>(q.type === 'match' ? Array(q.left.length).fill('') : q.type === 'label' ? Array(q.labelChoices.length).fill('') : q.type === 'multi' ? [] : '');
  const [rev, setRev] = useState<any>(null); const [checks, setChecks] = useState<boolean[]>([]);
  const [conf, setConf] = useState(2); const [sched, setSched] = useState<any>(null); const [err, setErr] = useState(''); const [saved, setSaved] = useState(false); const [override, setOverride] = useState(false);
  const t0 = useRef(Date.now());
  useEffect(() => { t0.current = Date.now(); }, [q.id]);
  const selfGraded = q.type === 'draw' || q.type === 'short';
  const ready = q.type === 'match' || q.type === 'label' ? given.every((x: string) => x) : q.type === 'multi' ? given.length > 0 : q.type === 'draw' ? true : String(given).trim().length > 0;

  async function check() { const r = await fetch('/api/check', { method: 'POST', body: JSON.stringify({ qid: q.id, given: q.type === 'multi' ? given.join(',') : given }) }).then(r => r.json()); setRev(r); setChecks(Array(r.rubric?.length || 0).fill(false)); }
  const selfOk = checks.length ? checks.filter(Boolean).length >= Math.ceil(checks.length * 0.75) : false;
  const correct = rev ? (rev.correct === null ? selfOk : rev.correct || override) : false;
  async function save() {
    const r = await fetch('/api/attempt', { method: 'POST', body: JSON.stringify({ qid: q.id, given: q.type === 'multi' ? given.join(',') : q.type === 'draw' ? '[drawing]' : given, selfCorrect: rev.correct === null ? selfOk : override, override, seconds: (Date.now() - t0.current) / 1000, confidence: conf, error: correct ? null : err || (conf === 1 ? 'uncertain' : 'unclassified'), mode, examId }) });
    if (!r.ok) { alert('تعذّر الحفظ، تحقق من الاتصال وحاول مرة ثانية.'); return; }
    setSched(await r.json()); setSaved(true); onDone({ correct, given, qid: q.id });
  }
  // Exam mode: no feedback during the exam; answers are graded together at the end.
  const examSubmit = () => onDone({ correct: false, given: q.type === 'multi' ? given.join(',') : q.type === 'draw' ? '[drawing]' : given });

  const opt = (i: number, text: string) => { const v = L[i]; const sel = q.type === 'multi' ? given.includes(v.toUpperCase()) : given === v;
    return <button key={i} type="button" disabled={!!rev} onClick={() => q.type === 'multi' ? setGiven(sel ? given.filter((x: string) => x !== v.toUpperCase()) : [...given, v.toUpperCase()]) : setGiven(v)}
      className={`flex w-full items-start gap-3 rounded-xl border px-4 py-3 text-start ltr ${sel ? 'border-brand bg-brand-soft' : 'border-line bg-card hover:border-brand/50'} ${rev && rev.answer?.toLowerCase().includes(v) && q.type === 'mcq' && rev.answer.trim().toLowerCase()[0] === v ? 'ring-2 ring-ok' : ''}`}>
      <b className="text-muted">{v})</b><span>{text}</span></button>; };

  return (<article className="rounded-2xl border border-line bg-card p-5">
    <div className="mb-3 flex flex-wrap items-center gap-2 text-xs">
      <Badge c="mid">{TYPE_LABEL[q.type]}</Badge><Badge c="muted">Topic {q.topic}</Badge>
      {q.origin === 'generated' ? <Badge c="gen">سؤال تدريبي مولَّد</Badge> : <Badge c="ok">من مجموعات التدريب</Badge>}
      {q.conf !== 'high' && <Badge c="warn">ثقة {q.conf === 'medium' ? 'متوسطة' : 'منخفضة'}</Badge>}
      {q.concept && <Badge c="muted">{q.concept}</Badge>}
      <span className="text-muted ltr">{q.id}</span>
    </div>
    <h2 className="ltr mb-4 text-[17px] font-semibold leading-relaxed">{q.q}</h2>

    {(q.type === 'mcq' || q.type === 'multi') && <div className="space-y-2">{q.options.map((o: string, i: number) => opt(i, o))}{q.type === 'multi' && <p className="text-xs text-muted">اختر كل ما ينطبق.</p>}</div>}
    {q.type === 'tf' && <div className="grid grid-cols-2 gap-3">{['T', 'F'].map(v => <button key={v} type="button" disabled={!!rev} onClick={() => setGiven(v)} className={`rounded-xl border py-3 font-semibold ${given === v ? 'border-brand bg-brand-soft' : 'border-line'}`}>{v === 'T' ? 'صح · True' : 'خطأ · False'}</button>)}</div>}
    {q.type === 'fill' && <input dir="ltr" disabled={!!rev} value={given} onChange={e => setGiven(e.target.value)} onKeyDown={e => e.key === 'Enter' && ready && !rev && check()} placeholder="type the term…" className="w-full rounded-xl border border-line px-4 py-3" aria-label="الإجابة" />}
    {q.type === 'match' && <div className="space-y-2 ltr">{q.left.map((l: string, i: number) => <div key={i} className="grid gap-2 sm:grid-cols-2 sm:items-center"><span className="font-medium">{l}</span>
      <select disabled={!!rev} value={given[i]} onChange={e => { const g = [...given]; g[i] = e.target.value; setGiven(g); }} className="rounded-lg border border-line bg-card px-3 py-2"><option value="">— choose —</option>{q.right.map((r: string) => <option key={r}>{r}</option>)}</select></div>)}</div>}
    {q.type === 'label' && <div><Diagram id={q.diagram} /><div className="mt-3 space-y-2 ltr">{given.map((_: string, i: number) => <div key={i} className="flex items-center gap-2"><span className="grid h-7 w-7 place-items-center rounded-full bg-brand text-xs font-bold text-white">{i + 1}</span>
      <select disabled={!!rev} value={given[i]} onChange={e => { const g = [...given]; g[i] = e.target.value; setGiven(g); }} className="flex-1 rounded-lg border border-line bg-card px-3 py-2"><option value="">— label —</option>{q.labelChoices.map((r: string) => <option key={r}>{r}</option>)}</select></div>)}</div></div>}
    {q.type === 'draw' && <DrawPad onChange={d => setGiven(d)} />}
    {q.type === 'short' && <textarea dir="auto" disabled={!!rev} value={given} onChange={e => setGiven(e.target.value)} rows={5} className="w-full rounded-xl border border-line px-4 py-3" placeholder="اكتب إجابتك: المفهوم + السبب + مثال" aria-label="الإجابة" />}

    {!rev && !exam && <div className="mt-4"><p className="mb-1 text-sm text-muted">قبل التحقق: كم أنت متأكد؟</p><div className="grid grid-cols-3 gap-2">{[[1, 'أخمّن'], [2, 'متردد'], [3, 'متأكد']].map(([v, l]) => <button key={v} type="button" onClick={() => setConf(v as number)} className={`rounded-lg border py-2 text-sm ${conf === v ? 'border-brand bg-brand-soft font-semibold' : 'border-line'}`}>{l}</button>)}</div></div>}
    {!rev && <button type="button" disabled={!ready} onClick={exam ? examSubmit : check} className="mt-4 w-full rounded-xl bg-brand py-3 font-semibold text-white disabled:opacity-40">{exam ? 'اعتمد الإجابة ←' : selfGraded ? 'اعرض الإجابة النموذجية' : 'تحقّق'}</button>}

    {rev && <div className="mt-4 space-y-3">
      {rev.correct !== null && <div className={`rounded-xl p-3 font-semibold ${rev.correct || override ? 'bg-ok-soft text-ok' : 'bg-bad-soft text-bad'}`}>{rev.correct || override ? '✓ إجابة صحيحة' : '✗ إجابة خاطئة'}</div>}
      <div className="ltr rounded-xl bg-paper p-4 text-sm">
        {q.type === 'match' ? rev.pairs.map((p: string[]) => <div key={p[0]}><b>{p[0]}</b> → {p[1]}</div>)
          : q.type === 'label' ? rev.markers.map((m: string, i: number) => <div key={m}><b>{i + 1}</b> → {m}</div>)
          : <div><b>Answer:</b> {rev.answer}</div>}
        {rev.why && <div className="mt-1 text-muted">{rev.why}</div>}
        {rev.trap && <div className="mt-1 text-amber">⚠ Trap: {rev.trap}</div>}
        {rev.flags && <div className="mt-1 text-amber">Source note: {rev.flags}</div>}
        <div className="mt-2 text-xs text-muted">Source: {rev.src}</div>
      </div>
      {rev.correct === false && q.type === 'fill' && <label className="flex items-center gap-2 text-sm"><input type="checkbox" checked={override} onChange={e => setOverride(e.target.checked)} />إجابتي صحيحة لكن بصياغة مختلفة</label>}
      {rev.rubric && <fieldset className="rounded-xl border border-line p-4"><legend className="px-1 text-sm font-semibold">قيّم إجابتك بصدق (تحتاج {Math.ceil(rev.rubric.length * 0.75)} من {rev.rubric.length})</legend>
        {rev.rubric.map((r: string, i: number) => <label key={i} className="ltr flex items-start gap-2 py-1 text-sm"><input type="checkbox" className="mt-1" checked={checks[i]} onChange={e => { const c = [...checks]; c[i] = e.target.checked; setChecks(c); }} />{r}</label>)}</fieldset>}
      {rev.credit !== null && rev.credit > 0 && rev.credit < 1 && <p className="text-sm text-muted">درجة جزئية: {Math.round(rev.credit * 100)}%</p>}
      {!correct && conf === 3 && <div className="rounded-xl border border-bad bg-bad-soft p-3 text-sm text-bad"><b>تنبيه: كنت متأكدًا وإجابتك خاطئة.</b> هذا غالبًا مفهوم محفوظ بشكل غلط، فراجع الشرح أعلاه بتمعّن. سيعود لك هذا السؤال قريبًا وبصيغة مختلفة.</div>}
      {!correct && <label className="block text-sm">شخّص سبب الخطأ<select value={err} onChange={e => setErr(e.target.value)} className="mt-1 block w-full rounded-lg border border-line bg-card px-3 py-2"><option value="">— اختر —</option>{ERR.map(([k, v]) => <option key={k} value={k}>{v}</option>)}</select></label>}
      {saved && sched && <p className="text-xs text-muted">جدولة المراجعة: صندوق {sched.box} · يعود بعد {sched.intervalDays < 1 ? Math.round(sched.intervalDays * 1440) + ' دقيقة' : Math.round(sched.intervalDays) + ' يوم'}</p>}
      <button type="button" disabled={saved || (!exam && !correct && !err && conf !== 1)} onClick={save} className="w-full rounded-xl bg-ink py-3 font-semibold text-white disabled:opacity-40">{saved ? 'تم الحفظ ✓' : 'حفظ والتالي ←'}</button>
    </div>}
  </article>);
}
