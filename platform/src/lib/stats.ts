import { db } from './db';
import { mastery } from './engine';
import { topics, qById } from './content';
export async function overview() {
  const d = await db(); const m = await mastery();
  const att = await d.all('SELECT * FROM attempts ORDER BY ts DESC');
  const lessons = new Map((await d.all('SELECT * FROM lesson_progress')).map(r => [Number(r.topic), r]));
  const [prof] = await d.all('SELECT * FROM profile WHERE id = 1');
  const total = m.reduce((s, t) => s + t.total, 0);
  const overall = Math.round(m.reduce((s, t) => s + t.mastery * t.total, 0) / total);
  const due = m.reduce((s, t) => s + t.due, 0);
  const acc = att.length ? Math.round(100 * att.filter(a => Number(a.correct)).length / att.length) : null;
  const weakest = [...m].filter(t => t.seen > 0).sort((a, b) => a.mastery - b.mastery).slice(0, 3);
  const unread = topics.filter(t => !lessons.has(t.n)).sort((a, b) => a.priority - b.priority);
  const mistakes = att.filter(a => !Number(a.correct)).slice(0, 6).map(a => ({ ...a, q: qById.get(a.qid) }));
  const tasks: { t: string; href: string; done?: boolean }[] = [];
  if (due) tasks.push({ t: `مراجعة ${due} سؤال حان موعدها (تكرار متباعد)`, href: '/practice?mode=review' });
  if (unread[0]) tasks.push({ t: `اقرأ درس: ${unread[0].ar}`, href: `/course/${unread[0].n}` });
  if (weakest[0] && weakest[0].mastery < 60) tasks.push({ t: `تدريب مركّز على أضعف موضوع (Topic ${weakest[0].n})`, href: `/practice?topics=${weakest[0].n}` });
  tasks.push({ t: '15 سؤالًا تكيّفيًا مختلطًا', href: '/practice?mode=adaptive' });
  const next = due ? tasks[0] : unread[0] ? { t: `ابدأ بدرس ${unread[0].ar}`, href: `/course/${unread[0].n}` } : tasks[tasks.length - 1];
  return { m, overall, due, acc, attempts: att.length, weakest, mistakes, tasks, next, examTs: Number(prof.exam_ts), lessons };
}
export async function analytics() {
  const d = await db(); const att = await d.all('SELECT * FROM attempts ORDER BY ts');
  const byType: Record<string, { c: number; n: number }> = {}; const byErr: Record<string, number> = {}; const byDay: Record<string, { c: number; n: number }> = {};
  for (const a of att) { const t = byType[a.qtype] ||= { c: 0, n: 0 }; t.n++; t.c += Number(a.correct);
    if (a.error) byErr[a.error] = (byErr[a.error] || 0) + 1;
    const day = new Date(Number(a.ts)).toISOString().slice(0, 10); const x = byDay[day] ||= { c: 0, n: 0 }; x.n++; x.c += Number(a.correct); }
  const exams = await d.all('SELECT * FROM exams WHERE finished IS NOT NULL ORDER BY started DESC');
  const repeat = await d.all('SELECT qid, wrong FROM review_state WHERE wrong >= 2 ORDER BY wrong DESC LIMIT 10');
  return { byType, byErr, byDay, exams, repeat: repeat.map(r => ({ ...r, q: qById.get(r.qid) })), total: att.length, mastery: await mastery() };
}
