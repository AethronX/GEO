import { analytics } from '@/lib/stats';
import { sbServer } from '@/lib/supabase/server';
import { topics, ERRORS, TYPE_LABEL } from '@/lib/content';
import { Card, H, Bar, Empty } from '@/components/ui';
export const dynamic = 'force-dynamic';
export default async function A() {
  const a = await analytics(await sbServer()); const r = a.readiness; const errs = Object.entries(a.byErr).sort((x, y) => y[1] - x[1]); const maxE = errs[0]?.[1] || 1;
  const days = Object.entries(a.byDay).slice(-14);
  return (<div className="space-y-4"><H sub={`${a.total} محاولة مسجّلة. كل الأرقام هنا محسوبة من بياناتك الفعلية فقط.`}>التحليل</H>
    {!a.total && <Empty>لا توجد بيانات بعد. ابدأ جلسة تدريب وستظهر التحليلات هنا.</Empty>}
    <Card><h2 className="font-bold">الجاهزية المقاسة</h2><p className="mb-3 text-xs text-muted">قياس لما أتقنته فعلًا في التطبيق، وليس توقّعًا لدرجتك في الامتحان الحقيقي.</p>
      {r.score === null ? <Empty>تحتاج بيانات أكثر (3 مكوّنات على الأقل) قبل حساب الجاهزية.</Empty> : <b className="text-3xl">{r.score}%</b>}
      <div className="mt-3 space-y-2">{r.parts.map(p => <div key={p.k}><div className="flex justify-between text-sm"><span>{p.k}</span><span className="text-muted">{p.v === null ? 'لا بيانات' : p.v + '%'}</span></div>{p.v !== null && <Bar v={p.v} />}</div>)}</div>
      {r.reasons.length > 0 && <ul className="mt-3 list-disc space-y-1 ps-5 text-sm text-amber">{r.reasons.map(x => <li key={x}>{x}</li>)}</ul>}</Card>
    <div className="grid gap-4 md:grid-cols-2">
      <Card><h2 className="mb-1 font-bold">معايرة الثقة</h2><p className="mb-3 text-xs text-muted">الدقة حسب مستوى ثقتك (التدريب فقط)</p>{[1, 2, 3].map(c => { const v = a.cal[c]; return <div key={c} className="mb-2"><div className="flex justify-between text-sm"><span>{['', 'غير متأكد', 'متوسط', 'متأكد جدًا'][c]}</span><span className="text-muted">{v.n ? Math.round(100 * v.c / v.n) + '% (' + v.n + ')' : '—'}</span></div>{v.n > 0 && <Bar v={100 * v.c / v.n} />}</div>; })}</Card>
      <Card><h2 className="mb-1 font-bold">أضعف المفاهيم</h2><p className="mb-3 text-xs text-muted">مستوى المفهوم داخل الموضوع، حتى لا يخفي متوسط الموضوع نقطة ضعف</p>{a.concepts.length ? <ul className="space-y-2 text-sm">{a.concepts.slice(0, 8).map(c => <li key={c.topic + c.concept}><div className="flex justify-between"><span className="ltr">T{c.topic} · {c.concept}</span><span className="text-muted">{c.mastery}%{c.hc ? ' · ⚠ ثقة خاطئة' : ''}</span></div><Bar v={c.mastery} tone="amber" /></li>)}</ul> : <Empty>—</Empty>}</Card>
    </div>
    <Card><h2 className="mb-3 font-bold">الإتقان حسب الموضوع</h2><div className="space-y-2">{a.mastery.map(m => <div key={m.n}><div className="flex justify-between text-sm"><span>{m.n} · {topics.find(t => t.n === m.n)!.ar}</span><span className="text-muted">{m.mastery}% · شوهد {m.seen}/{m.total}</span></div><Bar v={m.mastery} /></div>)}</div></Card>
    <div className="grid gap-4 md:grid-cols-2">
      <Card><h2 className="mb-3 font-bold">الدقة حسب نوع السؤال</h2>{Object.entries(a.byType).length ? Object.entries(a.byType).map(([k, v]) => <div key={k} className="mb-2"><div className="flex justify-between text-sm"><span>{TYPE_LABEL[k as keyof typeof TYPE_LABEL]}</span><span className="text-muted">{Math.round(100 * v.c / v.n)}% ({v.n})</span></div><Bar v={100 * v.c / v.n} /></div>) : <Empty>—</Empty>}</Card>
      <Card><h2 className="mb-3 font-bold">أسباب الأخطاء المتكررة</h2>{errs.length ? errs.map(([k, v]) => <div key={k} className="mb-2"><div className="flex justify-between text-sm"><span>{ERRORS[k] || 'غير مصنّف'}</span><span className="text-muted">{v}</span></div><Bar v={100 * v / maxE} tone="bad" /></div>) : <Empty>—</Empty>}</Card>
    </div>
    <Card><h2 className="mb-3 font-bold">التحسّن عبر الأيام</h2>{days.length ? <table className="w-full text-sm"><thead><tr className="text-muted"><th className="text-start">اليوم</th><th>محاولات</th><th>الدقة</th><th className="w-1/2"></th></tr></thead><tbody>{days.map(([d, v]) => <tr key={d}><td className="ltr py-1">{d}</td><td className="text-center">{v.n}</td><td className="text-center">{Math.round(100 * v.c / v.n)}%</td><td><Bar v={100 * v.c / v.n} /></td></tr>)}</tbody></table> : <Empty>—</Empty>}</Card>
    <div className="grid gap-4 md:grid-cols-2">
      <Card><h2 className="mb-3 font-bold">أسئلة أخطأت فيها أكثر من مرة</h2>{a.repeat.length ? <ul className="ltr space-y-2 text-sm">{a.repeat.map((r: any) => <li key={r.qid}>✗{r.wrong} · {r.q?.q}</li>)}</ul> : <Empty>—</Empty>}</Card>
      <Card><h2 className="mb-3 font-bold">سجل الاختبارات</h2>{a.exams.length ? <ul className="space-y-1 text-sm">{a.exams.map((e: any) => <li key={e.id} className="flex justify-between"><span className="ltr">{new Date(e.started).toLocaleString('en-GB', { timeZone: 'Asia/Muscat' })}</span><b>{Number(e.score)}%</b><span className="text-muted">{e.total} سؤال</span></li>)}</ul> : <Empty>—</Empty>}</Card>
    </div></div>);
}
