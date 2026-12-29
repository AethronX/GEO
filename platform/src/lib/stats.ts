import type { SupabaseClient } from '@supabase/supabase-js';
import { mastery, conceptMastery } from './engine';
import { topics, qById } from './content';
const num = (x: any) => Date.parse(x);
async function allAttempts(sb: SupabaseClient) {
  const out: any[] = []; for (let i = 0; ; i += 1000) { const { data } = await sb.from('attempts').select('*').order('ts', { ascending: false }).range(i, i + 999); out.push(...(data || [])); if (!data || data.length < 1000) break; } return out;
}
export async function overview(sb: SupabaseClient) {
  const [m, att, les, prof] = await Promise.all([mastery(sb), allAttempts(sb), sb.from('lesson_progress').select('*'), sb.from('profiles').select('*').maybeSingle()]);
  const lessons = new Map((les.data || []).map((r: any) => [r.topic as number, r]));
  const total = m.reduce((s, t) => s + t.total, 0);
  const overall = Math.round(m.reduce((s, t) => s + t.mastery * t.total, 0) / total);
  const due = m.reduce((s, t) => s + t.due, 0);
  const acc = att.length ? Math.round(100 * att.filter(a => a.correct).length / att.length) : null;
  const weakest = [...m].filter(t => t.seen > 0).sort((a, b) => a.mastery - b.mastery).slice(0, 3);
  const unread = topics.filter(t => !lessons.has(t.n)).sort((a, b) => a.priority - b.priority);
  const mistakes = att.filter(a => !a.correct).slice(0, 6).map(a => ({ ...a, q: qById.get(a.qid) }));
  const hc = att.filter(a => !a.correct && a.confidence === 3).length;
  const tasks: { t: string; why: string; href: string }[] = [];
  if (hc) tasks.push({ t: `صحّح ${hc} مفهومًا خاطئًا أجبت عنه بثقة عالية`, why: 'تشخيص · أخطر نوع خطأ لأنه يتكرر في الامتحان', href: '/practice?mode=mistakes' });
  if (due) tasks.push({ t: `راجع ${due} سؤالًا حان موعدها`, why: 'استرجاع · قبل أن تُنسى', href: '/practice?mode=review' });
  if (unread[0]) tasks.push({ t: `اقرأ درس: ${unread[0].ar}`, why: 'تعلّم · موضوع لم تقرأه بعد', href: `/course/${unread[0].n}` });
  if (weakest[0] && weakest[0].mastery < 60) tasks.push({ t: `تدريب مركّز على Topic ${weakest[0].n}`, why: `تطبيق · أضعف موضوع (${weakest[0].mastery}%)`, href: `/practice?topics=${weakest[0].n}` });
  tasks.push({ t: '15 سؤالًا تكيّفيًا مختلطًا', why: 'تثبيت · خلط المواضيع يقوّي الاسترجاع', href: '/practice?mode=adaptive' });
  return { m, overall, due, acc, attempts: att.length, weakest, mistakes, tasks: tasks.slice(0, 4), next: tasks[0], examTs: num(prof.data?.exam_at || '2027-01-02T15:00:00+04:00'), lessons, name: prof.data?.display_name };
}
export async function analytics(sb: SupabaseClient) {
  const att = (await allAttempts(sb)).reverse();
  const byType: Record<string, { c: number; n: number }> = {}; const byErr: Record<string, number> = {}; const byDay: Record<string, { c: number; n: number }> = {};
  const cal = { 1: { c: 0, n: 0 }, 2: { c: 0, n: 0 }, 3: { c: 0, n: 0 } } as Record<number, { c: number; n: number }>;
  const byDiff: Record<number, { c: number; n: number }> = { 1: { c: 0, n: 0 }, 2: { c: 0, n: 0 }, 3: { c: 0, n: 0 } };
  for (const a of att) { const t = byType[a.qtype] ||= { c: 0, n: 0 }; t.n++; t.c += a.correct ? 1 : 0;
    if (a.error) byErr[a.error] = (byErr[a.error] || 0) + 1;
    const day = String(a.ts).slice(0, 10); const x = byDay[day] ||= { c: 0, n: 0 }; x.n++; x.c += a.correct ? 1 : 0;
    if (a.mode !== 'exam' && cal[a.confidence]) { cal[a.confidence].n++; cal[a.confidence].c += a.correct ? 1 : 0; }
    const q = qById.get(a.qid); if (q) { byDiff[q.difficulty].n++; byDiff[q.difficulty].c += a.correct ? 1 : 0; } }
  const [{ data: exams }, { data: repeat }, mas, concepts] = await Promise.all([
    sb.from('exams').select('*').not('finished', 'is', null).order('started', { ascending: false }),
    sb.from('review_state').select('qid, wrong, hc_wrong').gte('wrong', 2).order('wrong', { ascending: false }).limit(10), mastery(sb), conceptMastery(sb)]);
  return { byType, byErr, byDay, cal, byDiff, exams: exams || [], repeat: (repeat || []).map(r => ({ ...r, q: qById.get(r.qid) })), total: att.length, mastery: mas, concepts, readiness: readiness(mas, byType, byDiff, exams || [], cal, concepts) };
}
/** Measured readiness — transparent components, not a prediction of the real grade. */
function readiness(m: any[], byType: any, byDiff: any, exams: any[], cal: any, concepts: any[]) {
  const n = m.reduce((s, t) => s + t.total, 0);
  const coverage = Math.round(100 * m.filter(t => t.seen >= 10).length / m.length);
  const mast = Math.round(m.reduce((s, t) => s + t.mastery * t.total, 0) / n);
  const types = Object.values(byType) as any[]; const typeMin = types.length ? Math.round(Math.min(...types.filter(v => v.n >= 3).map(v => 100 * v.c / v.n), 100)) : 0;
  const hard = byDiff[3].n >= 5 ? Math.round(100 * byDiff[3].c / byDiff[3].n) : null;
  const lastExam = exams[0] ? Number(exams[0].score) : null;
  const overconf = cal[3].n >= 5 ? Math.round(100 - 100 * cal[3].c / cal[3].n) : null;
  const weakConcepts = concepts.filter(c => c.mastery < 40 && c.seen >= 2).length;
  const parts = [
    { k: 'تغطية المواضيع (≥10 أسئلة لكل موضوع)', v: coverage },
    { k: 'الإتقان الثابت (صناديق التكرار)', v: mast },
    { k: 'أضعف نوع سؤال', v: typeMin },
    { k: 'الأسئلة الصعبة', v: hard },
    { k: 'آخر اختبار محاكاة', v: lastExam },
  ];
  const known = parts.filter(p => p.v !== null) as { k: string; v: number }[];
  const score = known.length >= 3 ? Math.round(known.reduce((s, p) => s + p.v, 0) / known.length) : null;
  const reasons: string[] = [];
  if (coverage < 100) reasons.push(`${m.filter(t => t.seen < 10).length} مواضيع لم تُغطَّ بعد بما يكفي.`);
  if (overconf !== null && overconf > 25) reasons.push(`${overconf}% من إجاباتك «متأكد جدًا» كانت خاطئة، فثقتك أعلى من دقتك.`);
  if (weakConcepts) reasons.push(`${weakConcepts} مفاهيم إتقانها أقل من 40%.`);
  if (lastExam === null) reasons.push('لم تجرّب محاكي الاختبار بعد.');
  return { score, parts, reasons, overconf };
}
