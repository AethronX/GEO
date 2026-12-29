import { notFound } from 'next/navigation';
import { marked } from 'marked';
import { topicByN, STATUS_LABEL, questions, TYPE_LABEL } from '@/lib/content';
import { Badge, Btn, Card } from '@/components/ui';
import MarkRead from './MarkRead';
export default async function TopicPage({ params }: { params: Promise<{ n: string }> }) {
  const { n } = await params; const t = topicByN(+n); if (!t) notFound();
  const s = STATUS_LABEL[t.status]; const qs = questions.filter(q => q.topic === t.n);
  const types = Object.entries(qs.reduce((a: Record<string, number>, q) => (a[q.type] = (a[q.type] || 0) + 1, a), {}));
  const html = (marked.parse(t.lesson) as string).replace(/<(p|li|td|th|h[2-4])>/g, '<$1 dir="auto">');
  return (<div className="space-y-4">
    <div><span className="ltr text-sm text-muted">Topic {t.n}</span><h1 className="text-2xl font-bold">{t.ar}</h1><p className="ltr text-muted">{t.en}</p></div>
    <Card className={t.status === 'reference' ? 'border-amber bg-amber-soft' : ''}>
      <div className="flex flex-wrap gap-2"><Badge c={s.c}>{s.t}</Badge>{t.priority === 1 && <Badge c="warn">أولوية الفاينل</Badge>}</div>
      <dl className="mt-3 grid gap-1 text-sm sm:grid-cols-3"><div><dt className="text-muted">المصدر</dt><dd className="ltr">{t.slides || (t.status === 'lab' ? 'Lab 10 worksheet + practice collections' : 'General reference (Tarbuck & Lutgens 12e)')}</dd></div>
        <div><dt className="text-muted">الكتاب</dt><dd className="ltr">Tarbuck & Lutgens §{t.sec}</dd></div><div><dt className="text-muted">اللاب</dt><dd className="ltr">{t.lab}</dd></div></dl>
      {t.status === 'reference' && <p className="mt-3 text-sm text-amber">⚠ لا توجد شرائح هذا الموضوع في المنصة. المحتوى من مرجع عام، وسيُستبدل بمحتوى الدكتورة عند رفع الشرائح.</p>}
    </Card>
    <div className="flex flex-wrap gap-2"><Btn href={`/practice?topics=${t.n}`}>تدرّب على هذا الموضوع ({qs.length})</Btn><Btn kind="ghost" href={`/exam?topics=${t.n}`}>اختبار قصير</Btn></div>
    <Card><p className="mb-2 text-sm text-muted">أنواع الأسئلة المتاحة</p><div className="flex flex-wrap gap-2">{types.map(([k, v]) => <Badge key={k} c="muted">{TYPE_LABEL[k as keyof typeof TYPE_LABEL]} · {v}</Badge>)}</div></Card>
    <Card><article className="prose-geo" dangerouslySetInnerHTML={{ __html: html }} /></Card>
    <MarkRead topic={t.n} />
  </div>);
}
