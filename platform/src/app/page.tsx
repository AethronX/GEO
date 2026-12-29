import Link from 'next/link';
import { overview } from '@/lib/stats';
import { sbServer } from '@/lib/supabase/server';
import { topics } from '@/lib/content';
import { Card, Bar, Badge, Btn, Empty } from '@/components/ui';
export const dynamic = 'force-dynamic';
export default async function Home() {
  const o = await overview(await sbServer());
  const days = Math.max(0, Math.ceil((o.examTs - Date.now()) / 86400000));
  return (<div className="space-y-5">
    <div className="flex flex-wrap items-end justify-between gap-3">
      <div><p className="text-sm text-muted">ERSC 2101 · Introduction to Geology I</p><h1 className="text-2xl font-bold">لوحة التعلّم</h1></div>
      <div className="rounded-xl bg-ink px-4 py-2 text-white"><span className="text-xs opacity-80">الفاينل · السبت 2 يناير 3:00 م · 45%</span><b className="block text-lg">{days === 0 ? 'اليوم' : `بعد ${days} ${days === 1 ? 'يوم' : 'أيام'}`}</b></div>
    </div>
    <div className="grid gap-4 md:grid-cols-3">
      <Card><p className="text-sm text-muted">الإتقان الكلي</p><b className="text-3xl">{o.overall}%</b><div className="mt-2"><Bar v={o.overall} /></div><p className="mt-2 text-xs text-muted">محسوب من صناديق التكرار المتباعد لكل الأسئلة</p></Card>
      <Card><p className="text-sm text-muted">مراجعات مستحقة</p><b className="text-3xl">{o.due}</b><p className="mt-2 text-xs text-muted">{o.attempts} محاولة · الدقة {o.acc === null ? '—' : o.acc + '%'}</p></Card>
      <Card className="border-brand bg-brand-soft"><p className="text-sm text-brand">النشاط المقترح الآن</p><b className="mt-1 block">{o.next.t}</b><span className="text-xs text-brand">{o.next.why}</span><div className="mt-3"><Btn href={o.next.href}>ابدأ</Btn></div></Card>
    </div>
    <div className="grid gap-4 md:grid-cols-2">
      <Card><h2 className="mb-3 font-bold">مهام اليوم</h2><ol className="space-y-2">{o.tasks.map((t, i) => <li key={i}><Link href={t.href} className="flex items-center gap-3 rounded-xl border border-line px-3 py-2.5 hover:bg-paper"><span className="grid h-6 w-6 shrink-0 place-items-center rounded-full bg-brand-soft text-xs font-bold text-brand">{i + 1}</span><span>{t.t}<span className="block text-xs text-muted">{t.why}</span></span></Link></li>)}</ol></Card>
      <Card><h2 className="mb-3 font-bold">أضعف المواضيع</h2>{o.weakest.length ? <ul className="space-y-3">{o.weakest.map(t => <li key={t.n}><Link href={`/practice?topics=${t.n}`} className="block"><div className="mb-1 flex justify-between text-sm"><span>{topics.find(x => x.n === t.n)!.ar}</span><span className="text-muted">{t.mastery}%</span></div><Bar v={t.mastery} tone="amber" /></Link></li>)}</ul> : <Empty>تظهر هنا بعد أول جلسة تدريب.</Empty>}</Card>
    </div>
    <Card><div className="mb-3 flex items-center justify-between"><h2 className="font-bold">التقدّم حسب الموضوع</h2><Link href="/course" className="text-sm text-brand">كل الدروس ←</Link></div>
      <div className="grid gap-x-8 gap-y-3 md:grid-cols-2">{o.m.map(t => { const tp = topics.find(x => x.n === t.n)!; return <Link key={t.n} href={`/course/${t.n}`} className="block">
        <div className="mb-1 flex items-center justify-between gap-2 text-sm"><span><b className="text-muted ltr">{t.n}</b> · {tp.ar} {tp.priority === 1 && <Badge c="warn">أولوية</Badge>} {o.lessons.has(t.n) && <Badge c="ok">مقروء</Badge>}</span><span className="text-muted">{t.mastery}% · {t.seen}/{t.total}</span></div><Bar v={t.mastery} /></Link>; })}</div></Card>
    <Card><div className="mb-3 flex items-center justify-between"><h2 className="font-bold">آخر الأخطاء</h2><Link href="/mistakes" className="text-sm text-brand">كل الأخطاء ←</Link></div>
      {o.mistakes.length ? <ul className="divide-y divide-line">{o.mistakes.map((a: any) => <li key={a.id} className="py-2 text-sm"><span className="ltr block">{a.q?.q}</span><span className="text-xs text-muted">Topic {a.topic} · الصحيح: <span className="ltr">{a.q?.type === 'match' || a.q?.type === 'label' ? '—' : a.q?.answer}</span></span></li>)}</ul> : <Empty>ما في أخطاء مسجّلة بعد.</Empty>}</Card>
  </div>);
}
