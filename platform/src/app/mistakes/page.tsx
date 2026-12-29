import { db } from '@/lib/db';
import { qById, ERRORS, TYPE_LABEL } from '@/lib/content';
import { Card, H, Btn, Empty, Badge } from '@/components/ui';
export const dynamic = 'force-dynamic';
export default async function M() {
  const d = await db(); const rows = await d.all('SELECT a.*, r.box FROM attempts a LEFT JOIN review_state r ON r.qid = a.qid WHERE a.correct = 0 ORDER BY a.ts DESC LIMIT 200');
  const seen = new Set<string>(); const list = rows.filter(r => !seen.has(r.qid) && seen.add(r.qid));
  return (<div className="space-y-4"><H sub="آخر خطأ لكل سؤال. السؤال يخرج من هذه القائمة عمليًا عندما يرتفع صندوقه بالإجابات الصحيحة.">سجل الأخطاء</H>
    {list.length > 0 && <Btn href="/practice?mode=mistakes">أعد حل أخطائي الآن</Btn>}
    {!list.length ? <Empty>لا أخطاء مسجّلة بعد.</Empty> : list.map(r => { const q = qById.get(r.qid)!; return <Card key={r.id}>
      <div className="mb-2 flex flex-wrap gap-2 text-xs"><Badge c="muted">Topic {q.topic}</Badge><Badge c="mid">{TYPE_LABEL[q.type]}</Badge><Badge c="warn">{ERRORS[r.error] || 'غير مصنّف'}</Badge>{Number(r.box) > 1 && <Badge c="ok">تحسّن: صندوق {r.box}</Badge>}</div>
      <p className="ltr font-medium">{q.q}</p><p className="ltr mt-1 text-sm"><span className="text-muted">Your answer:</span> {String(JSON.parse(r.given || '""'))}</p>
      <p className="ltr text-sm"><span className="text-muted">Correct:</span> {q.pairs ? q.pairs.map(p => p.join(' → ')).join(' · ') : q.markers ? q.markers.join(' · ') : q.answer}</p>{q.why && <p className="ltr text-sm text-muted">{q.why}</p>}</Card>; })}</div>);
}
