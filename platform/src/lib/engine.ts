// Adaptive engine: transparent Leitner scheduling + mastery-based difficulty.
import { db } from './db';
import { questions, qById, topics, Question } from './content';

export const INTERVAL_DAYS: Record<number, number> = { 1: 0, 2: 1, 3: 2, 4: 4, 5: 8 };
const DAY = 86400000;
export const AUTO = new Set(['mcq', 'multi', 'tf', 'fill', 'match', 'label']);

const norm = (s: string) => s.toLowerCase().replace(/\(.*?\)/g, '').replace(/[^a-z0-9\u0600-\u06ff ]/g, ' ').replace(/\s+/g, ' ').trim();

/** Grades auto-gradable answers. Returns null for self-assessed types. */
export function grade(q: Question, given: any): boolean | null {
  switch (q.type) {
    case 'mcq': case 'tf': return String(given).trim().toLowerCase().slice(0, 1) === q.answer.trim().toLowerCase().slice(0, 1);
    case 'multi': return [...String(given).toUpperCase().replace(/\s/g, '').split(',')].sort().join() === q.answer.toUpperCase().replace(/\s/g, '').split(',').sort().join();
    case 'fill': {
      const g = norm(String(given)); if (g.length < 2) return false;
      const alts = q.answer.split(/[;/]| or /).map(norm).filter(Boolean);
      return alts.some(a => a === g || (g.length >= 4 && (a.includes(g) || g.includes(a))));
    }
    case 'match': return Array.isArray(given) && q.pairs!.every((p, i) => given[i] === p[1]);
    case 'label': return Array.isArray(given) && q.markers!.every((m, i) => given[i] === m);
    default: return null;
  }
}

export async function record(a: { qid: string; given: any; correct: boolean; seconds?: number; confidence?: number; error?: string | null; mode?: string; examId?: string | null }) {
  const d = await db(); const q = qById.get(a.qid)!; const now = Date.now();
  await d.run('INSERT INTO attempts (qid, topic, qtype, ts, given, correct, seconds, confidence, error, mode, exam_id) VALUES (?,?,?,?,?,?,?,?,?,?,?)',
    [a.qid, q.topic, q.type, now, JSON.stringify(a.given ?? ''), a.correct ? 1 : 0, a.seconds ?? null, a.confidence ?? 2, a.correct ? null : (a.error || 'unclassified'), a.mode || 'practice', a.examId || null]);
  const [s] = await d.all('SELECT * FROM review_state WHERE qid = ?', [a.qid]);
  let box = s ? Number(s.box) : 1;
  if (!a.correct) box = 1; else if ((a.confidence ?? 2) >= 3 || !s) box = Math.min(5, box + 1);
  const next = now + INTERVAL_DAYS[box] * DAY;
  if (s) await d.run('UPDATE review_state SET box=?, seen=seen+1, wrong=wrong+?, next_due=?, last_ts=? WHERE qid=?', [box, a.correct ? 0 : 1, next, now, a.qid]);
  else await d.run('INSERT INTO review_state (qid, topic, box, seen, wrong, next_due, last_ts) VALUES (?,?,?,?,?,?,?)', [a.qid, q.topic, box, 1, a.correct ? 0 : 1, next, now]);
  return { box, nextDue: next };
}

export async function stateMap() {
  const rows = await (await db()).all('SELECT * FROM review_state');
  return new Map(rows.map(r => [r.qid as string, { box: Number(r.box), seen: Number(r.seen), wrong: Number(r.wrong), next: Number(r.next_due) }]));
}

/** Mastery per topic = mean over ALL topic questions of (box-1)/4 (unseen = 0). Transparent and conservative. */
export async function mastery() {
  const st = await stateMap();
  return topics.map(t => {
    const qs = questions.filter(q => q.topic === t.n);
    const seen = qs.filter(q => st.has(q.id));
    const m = qs.reduce((s, q) => s + (st.has(q.id) ? (st.get(q.id)!.box - 1) / 4 : 0), 0) / (qs.length || 1);
    const due = qs.filter(q => st.has(q.id) && st.get(q.id)!.next <= Date.now()).length;
    return { n: t.n, total: qs.length, seen: seen.length, mastery: Math.round(m * 100), due, priority: t.priority };
  });
}

/** Adaptive selection. mode: adaptive | review | mistakes | new */
export async function select(opts: { topics?: number[]; types?: string[]; count: number; mode: string }) {
  const st = await stateMap(); const now = Date.now();
  const recent = await (await db()).all('SELECT topic, correct FROM attempts ORDER BY ts DESC LIMIT 400');
  const acc = new Map<number, { c: number; n: number }>();
  for (const r of recent) { const k = Number(r.topic); const v = acc.get(k) || { c: 0, n: 0 }; if (v.n < 15) { v.n++; v.c += Number(r.correct); } acc.set(k, v); }
  const topicAcc = (t: number) => { const v = acc.get(t); return v && v.n >= 5 ? v.c / v.n : null; };
  let pool = questions.filter(q => (!opts.topics?.length || opts.topics.includes(q.topic)) && (!opts.types?.length || opts.types.includes(q.type)));
  if (opts.mode === 'review') pool = pool.filter(q => st.has(q.id) && st.get(q.id)!.next <= now);
  if (opts.mode === 'mistakes') pool = pool.filter(q => st.has(q.id) && st.get(q.id)!.box === 1 && st.get(q.id)!.wrong > 0);
  if (opts.mode === 'new') pool = pool.filter(q => !st.has(q.id));
  if (opts.mode === 'adaptive') pool = pool.filter(q => !st.has(q.id) || st.get(q.id)!.next <= now); // hide mastered-not-due
  const prio = (n: number) => topics.find(t => t.n === n)?.priority ?? 3;
  const score = (q: Question) => {
    const s = st.get(q.id); const a = topicAcc(q.topic);
    let v = s ? s.box : 2.5;                        // weak boxes first, unseen in the middle
    v += (prio(q.topic) - 1) * 0.4;                  // exam-priority topics first
    if (a !== null) v += a >= 0.8 ? (3 - q.difficulty) * 0.4 : (q.difficulty - 1) * 0.4; // harder when mastered, easier when struggling
    return v + Math.random() * 0.8;                  // mix old and new
  };
  return pool.sort((x, y) => score(x) - score(y)).slice(0, opts.count);
}

/** Strip answers before sending to the browser. */
export const publicQ = (q: Question) => {
  const { answer, why, trap, rubric, ...rest } = q as any;
  const shuffle = <T,>(a: T[]) => a.map(x => [Math.random(), x] as const).sort((p, r) => p[0] - r[0]).map(p => p[1]);
  return { ...rest, pairs: undefined, left: q.pairs?.map(p => p[0]), right: q.pairs ? shuffle(q.pairs.map(p => p[1])) : undefined,
    labelChoices: q.markers ? shuffle([...q.markers]) : undefined, markers: undefined, rubricCount: rubric?.length };
};
export const reveal = (q: Question) => ({ answer: q.answer, why: q.why, trap: q.trap, rubric: q.rubric, pairs: q.pairs, markers: q.markers, src: q.src, flags: q.flags, conf: q.conf });
