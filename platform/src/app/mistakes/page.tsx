import { sbServer } from '@/lib/supabase/server';
import { qById, ERRORS, TYPE_LABEL } from '@/lib/content';
import { Card, H, Btn, Empty, Badge } from '@/components/ui';
export const dynamic = 'force-dynamic';
export default async function M() {
  const sb = await sbServer();
  const [{ data: rows }, { data: rs }] = await Promise.all([sb.from('attempts').select('*').eq('correct', false).order('ts', { ascending: false }).limit(300), sb.from('review_state').select('qid, box')]);
  const box = new Map((rs || []).map(r => [r.qid, r.box])); const seen = new Set<string>();
  const list = (rows || []).filter(r => !seen.has(r.qid) && seen.add(r.qid));
  const show = (g: any) => Array.isArray(g) ? g.join(' · ') : String(g ?? '—');
  return (<div className="space-y-4"><H sub="آخر خطأ لكل سؤال. يرتفع صندوق السؤال كلما أجبت عنه صحيحًا لاحقًا.">سجل الأخطاء</H>
    {list.length > 0 && <Btn href="/practice?mode=mistakes">أعد حل أخطائي الآن</Btn>}
    {!list.length ? <Empty>لا أخطاء مسجّلة بعد.</Empty> : list.map(r => { const q = qById.get(r.qid)!; const b = box.get(r.qid) || 1; return <Card key={r.id}>
      <div className="mb-2 flex flex-wrap gap-2 text-xs"><Badge c="muted">Topic {q.topic}</Badge>{q.concept && <Badge c="muted">{q.concept}</Badge>}<Badge c="mid">{TYPE_LABEL[q.type]}</Badge><Badge c="warn">{ERRORS[r.error] || 'غير مصنّف'}</Badge>{b > 1 && <Badge c="ok">تحسّن: صندوق {b}</Badge>}</div>
      <p className="ltr font-medium">{q.q}</p><p className="ltr mt-1 text-sm"><span className="text-muted">Your answer:</span> {show(r.given)}</p>
      <p className="ltr text-sm"><span className="text-muted">Correct:</span> {q.pairs ? q.pairs.map(p => p.join(' → ')).join(' · ') : q.markers ? q.markers.join(' · ') : q.answer}</p>{q.why && <p className="ltr text-sm text-muted">{q.why}</p>}</Card>; })}</div>);
}
