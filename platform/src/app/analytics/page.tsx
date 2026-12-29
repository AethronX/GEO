import { analytics } from '@/lib/stats';
import { topics, ERRORS, TYPE_LABEL } from '@/lib/content';
import { Card, H, Bar, Empty } from '@/components/ui';
export const dynamic = 'force-dynamic';
export default async function A() {
  const a = await analytics(); const errs = Object.entries(a.byErr).sort((x, y) => y[1] - x[1]); const maxE = errs[0]?.[1] || 1;
  const days = Object.entries(a.byDay).slice(-14);
  return (<div className="space-y-4"><H sub={`${a.total} محاولة مسجّلة. كل الأرقام هنا محسوبة من بياناتك الفعلية فقط.`}>التحليل</H>
    {!a.total && <Empty>لا توجد بيانات بعد. ابدأ جلسة تدريب وستظهر التحليلات هنا.</Empty>}
    <Card><h2 className="mb-3 font-bold">الإتقان حسب الموضوع</h2><div className="space-y-2">{a.mastery.map(m => <div key={m.n}><div className="flex justify-between text-sm"><span>{m.n} · {topics.find(t => t.n === m.n)!.ar}</span><span className="text-muted">{m.mastery}% · شوهد {m.seen}/{m.total}</span></div><Bar v={m.mastery} /></div>)}</div></Card>
    <div className="grid gap-4 md:grid-cols-2">
      <Card><h2 className="mb-3 font-bold">الدقة حسب نوع السؤال</h2>{Object.entries(a.byType).length ? Object.entries(a.byType).map(([k, v]) => <div key={k} className="mb-2"><div className="flex justify-between text-sm"><span>{TYPE_LABEL[k as keyof typeof TYPE_LABEL]}</span><span className="text-muted">{Math.round(100 * v.c / v.n)}% ({v.n})</span></div><Bar v={100 * v.c / v.n} /></div>) : <Empty>—</Empty>}</Card>
      <Card><h2 className="mb-3 font-bold">أسباب الأخطاء المتكررة</h2>{errs.length ? errs.map(([k, v]) => <div key={k} className="mb-2"><div className="flex justify-between text-sm"><span>{ERRORS[k] || 'غير مصنّف'}</span><span className="text-muted">{v}</span></div><Bar v={100 * v / maxE} tone="bad" /></div>) : <Empty>—</Empty>}</Card>
    </div>
    <Card><h2 className="mb-3 font-bold">التحسّن عبر الأيام</h2>{days.length ? <table className="w-full text-sm"><thead><tr className="text-muted"><th className="text-start">اليوم</th><th>محاولات</th><th>الدقة</th><th className="w-1/2"></th></tr></thead><tbody>{days.map(([d, v]) => <tr key={d}><td className="ltr py-1">{d}</td><td className="text-center">{v.n}</td><td className="text-center">{Math.round(100 * v.c / v.n)}%</td><td><Bar v={100 * v.c / v.n} /></td></tr>)}</tbody></table> : <Empty>—</Empty>}</Card>
    <div className="grid gap-4 md:grid-cols-2">
      <Card><h2 className="mb-3 font-bold">أسئلة أخطأت فيها أكثر من مرة</h2>{a.repeat.length ? <ul className="ltr space-y-2 text-sm">{a.repeat.map((r: any) => <li key={r.qid}>✗{r.wrong} · {r.q?.q}</li>)}</ul> : <Empty>—</Empty>}</Card>
      <Card><h2 className="mb-3 font-bold">سجل الاختبارات</h2>{a.exams.length ? <ul className="space-y-1 text-sm">{a.exams.map((e: any) => <li key={e.id} className="flex justify-between"><span className="ltr">{new Date(Number(e.started)).toLocaleString('en-GB')}</span><b>{Number(e.score)}%</b><span className="text-muted">{e.total} سؤال</span></li>)}</ul> : <Empty>—</Empty>}</Card>
    </div></div>);
}
