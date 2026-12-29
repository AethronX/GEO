// Adaptive engine — deterministic, explainable logic (grading, scheduling, mastery, selection).
// Weights are configurable starting values, NOT validated constants; calibrate them with real outcomes.
import type { SupabaseClient } from '@supabase/supabase-js';
import { questions, qById, topics, Question } from './content';

export const CONFIG = {
  // spaced repetition: base interval (days) per box; box 1 = immediate remediation (10 minutes)
  baseDays: { 1: 10 / 1440, 2: 1, 3: 3, 4: 7, 5: 14 } as Record<number, number>,
  confFactor: { 1: 0.6, 2: 1, 3: 1.3 } as Record<number, number>,  // correct answers only
  hardFactor: 0.8,                                                   // difficulty-3 items come back sooner
  // selection priority weights (sum ≈ 1); each signal is normalised to 0..1
  w: { weakness: 0.25, overdue: 0.2, errorRate: 0.15, hcMisconception: 0.15, novelty: 0.1, topicPriority: 0.08, difficultyFit: 0.05, jitter: 0.02 },
};
const DAY = 86400000;
const AUTO = new Set(['mcq', 'multi', 'tf', 'fill', 'match', 'label']);
const norm = (s: string) => s.toLowerCase().replace(/\(.*?\)/g, '').replace(/[^a-z0-9\u0600-\u06ff. ]/g, ' ').replace(/\s+/g, ' ').trim();

/** Returns fraction 0..1 for auto-gradable types (partial credit for match/label), null for self-assessed types. */
export function grade(q: Question, given: any): number | null {
  if (!AUTO.has(q.type)) return null;
  switch (q.type) {
    case 'mcq': case 'tf': return String(given ?? '').trim().toLowerCase().slice(0, 1) === q.answer.trim().toLowerCase().slice(0, 1) ? 1 : 0;
    case 'multi': return String(given ?? '').toUpperCase().replace(/\s/g, '').split(',').sort().join() === q.answer.toUpperCase().replace(/\s/g, '').split(',').sort().join() ? 1 : 0;
    case 'fill': { const g = norm(String(given ?? '')); if (g.length < 1) return 0;
      const alts = q.answer.split(/[;/]| or /).map(norm).filter(Boolean);
      return alts.some(a => a === g || (g.length >= 4 && (a.includes(g) || g.includes(a)))) ? 1 : 0; }
    case 'match': return Array.isArray(given) ? q.pairs!.filter((p, i) => given[i] === p[1]).length / q.pairs!.length : 0;
    case 'label': return Array.isArray(given) ? q.markers!.filter((m, i) => given[i] === m).length / q.markers!.length : 0;
  }
  return 0;
}

type RS = { qid: string; box: number; seen: number; wrong: number; hc_wrong: number; next_due: string; last_ts: string; interval_days: number; last_conf: number | null };
export async function stateMap(sb: SupabaseClient) {
  const { data } = await sb.from('review_state').select('*').range(0, 4999);
  return new Map((data as RS[] || []).map(r => [r.qid, r]));
}

export async function record(sb: SupabaseClient, a: { qid: string; given: any; correct: boolean; seconds?: number; confidence?: number; error?: string | null; mode?: string; examId?: string | null }) {
  const q = qById.get(a.qid)!; const now = Date.now(); const conf = a.confidence ?? 2;
  const ins = await sb.from('attempts').insert({ qid: a.qid, topic: q.topic, qtype: q.type, given: a.given ?? null, correct: a.correct, seconds: a.seconds ?? null,
    confidence: conf, error: a.correct ? null : (a.error || 'unclassified'), mode: a.mode || 'practice', exam_id: a.examId || null });
  if (ins.error) throw new Error(ins.error.message);
  const { data: s } = await sb.from('review_state').select('*').eq('qid', a.qid).maybeSingle();
  let box = s ? s.box : 1;
  if (!a.correct) box = 1; else if (conf >= 2 || !s) box = Math.min(5, box + 1);       // a guessed correct answer does not promote
  let days = CONFIG.baseDays[box] * (a.correct ? CONFIG.confFactor[conf] : 1) * (q.difficulty >= 3 ? CONFIG.hardFactor : 1);
  if (s && s.wrong >= 2 && a.correct) days *= 0.7;                                        // repeated failures: consolidate sooner
  const row = { qid: a.qid, topic: q.topic, box, seen: (s?.seen || 0) + 1, wrong: (s?.wrong || 0) + (a.correct ? 0 : 1),
    hc_wrong: (s?.hc_wrong || 0) + (!a.correct && conf === 3 ? 1 : 0), last_conf: conf, interval_days: days,
    next_due: new Date(now + days * DAY).toISOString(), last_ts: new Date(now).toISOString() };
  const up = await sb.from('review_state').upsert(row);
  if (up.error) throw new Error(up.error.message);
  return { box, nextDue: row.next_due, intervalDays: +days.toFixed(3) };
}

export async function recentTopicAccuracy(sb: SupabaseClient) {
  const { data } = await sb.from('attempts').select('topic, correct').order('ts', { ascending: false }).limit(500);
  const acc = new Map<number, { c: number; n: number }>();
  for (const r of data || []) { const v = acc.get(r.topic) || { c: 0, n: 0 }; if (v.n < 15) { v.n++; v.c += r.correct ? 1 : 0; } acc.set(r.topic, v); }
  return (t: number) => { const v = acc.get(t); return v && v.n >= 5 ? v.c / v.n : null; };
}

/** Explainable priority score; returns questions plus the signal breakdown for transparency. */
export async function select(sb: SupabaseClient, opts: { topics?: number[]; types?: string[]; count: number; mode: string; exclude?: string[] }) {
  const st = await stateMap(sb); const now = Date.now(); const accOf = await recentTopicAccuracy(sb); const W = CONFIG.w;
  let pool = questions.filter(q => q.review_status !== 'needs_review' && (!opts.topics?.length || opts.topics.includes(q.topic)) && (!opts.types?.length || opts.types.includes(q.type)) && !opts.exclude?.includes(q.id));
  const due = (q: Question) => st.has(q.id) && Date.parse(st.get(q.id)!.next_due) <= now;
  if (opts.mode === 'review') pool = pool.filter(due);
  if (opts.mode === 'mistakes') pool = pool.filter(q => st.has(q.id) && st.get(q.id)!.box === 1 && st.get(q.id)!.wrong > 0);
  if (opts.mode === 'new') pool = pool.filter(q => !st.has(q.id));
  if (opts.mode === 'adaptive') pool = pool.filter(q => !st.has(q.id) || due(q));
  const scored = pool.map(q => {
    const s = st.get(q.id); const acc = accOf(q.topic); const target = acc === null ? 2 : acc >= 0.8 ? 3 : acc >= 0.6 ? 2 : 1;
    const sig = {
      weakness: s ? 1 - (s.box - 1) / 4 : 0.5,
      overdue: s && due(q) ? Math.min(1, (now - Date.parse(s.next_due)) / DAY / Math.max(1, s.interval_days) + 0.3) : 0,
      errorRate: s ? s.wrong / s.seen : 0,
      hcMisconception: s ? Math.min(1, s.hc_wrong / 2) : 0,
      novelty: s ? 0 : 1,
      topicPriority: (4 - (topics.find(t => t.n === q.topic)?.priority ?? 3)) / 3,
      difficultyFit: 1 - Math.abs(q.difficulty - target) / 2,
      jitter: Math.random(),
    };
    const score = (Object.keys(W) as (keyof typeof W)[]).reduce((a, k) => a + W[k] * sig[k], 0);
    return { q, score, sig };
  }).sort((a, b) => b.score - a.score);
  // rotation: at most one item per fact family and spread concepts
  const out: typeof scored = []; const fam = new Set<string>(); const concepts = new Map<string, number>();
  for (const x of scored) { if (out.length >= opts.count) break; if (fam.has(x.q.family)) continue;
    const c = `${x.q.topic}:${x.q.concept}`; if ((concepts.get(c) || 0) >= 2 && scored.length > opts.count * 3) continue;
    fam.add(x.q.family); concepts.set(c, (concepts.get(c) || 0) + 1); out.push(x); }
  return out;
}

/** Another form of the same concept for immediate re-testing after a mistake. */
export function followUp(qid: string, exclude: string[]) {
  const q = qById.get(qid)!;
  const same = questions.filter(x => x.id !== qid && !exclude.includes(x.id) && x.review_status !== 'needs_review' && x.topic === q.topic && x.concept === q.concept);
  const otherFamily = same.filter(x => x.family !== q.family);
  return (otherFamily.length ? otherFamily : same).sort(() => Math.random() - 0.5)[0] || null;
}

export async function mastery(sb: SupabaseClient) {
  const st = await stateMap(sb); const now = Date.now();
  return topics.map(t => {
    const qs = questions.filter(q => q.topic === t.n && q.review_status !== 'needs_review');
    const m = qs.reduce((s, q) => s + (st.has(q.id) ? (st.get(q.id)!.box - 1) / 4 : 0), 0) / (qs.length || 1);
    return { n: t.n, total: qs.length, seen: qs.filter(q => st.has(q.id)).length, mastery: Math.round(m * 100),
      due: qs.filter(q => st.has(q.id) && Date.parse(st.get(q.id)!.next_due) <= now).length, priority: t.priority };
  });
}

export async function conceptMastery(sb: SupabaseClient) {
  const st = await stateMap(sb); const by = new Map<string, { topic: number; concept: string; seen: number; boxSum: number; wrong: number; hc: number }>();
  for (const q of questions) { if (!st.has(q.id)) continue; const k = `${q.topic}|${q.concept}`; const s = st.get(q.id)!;
    const v = by.get(k) || { topic: q.topic, concept: q.concept || '—', seen: 0, boxSum: 0, wrong: 0, hc: 0 };
    v.seen++; v.boxSum += (s.box - 1) / 4; v.wrong += s.wrong; v.hc += s.hc_wrong; by.set(k, v); }
  return [...by.values()].map(v => ({ ...v, mastery: Math.round(100 * v.boxSum / v.seen) })).sort((a, b) => a.mastery - b.mastery);
}

export const publicQ = (q: Question) => {
  const shuffle = <T,>(a: T[]) => a.map(x => [Math.random(), x] as const).sort((p, r) => p[0] - r[0]).map(p => p[1]);
  return { id: q.id, topic: q.topic, type: q.type, difficulty: q.difficulty, q: q.q, options: q.options, src: q.src, flags: q.flags, conf: q.conf, origin: q.origin,
    concept: q.concept, bloom: q.bloom, diagram: q.diagram, left: q.pairs?.map(p => p[0]), right: q.pairs ? shuffle(q.pairs.map(p => p[1])) : undefined,
    labelChoices: q.markers ? shuffle([...q.markers]) : undefined, rubricCount: q.rubric?.length };
};
export const reveal = (q: Question) => ({ answer: q.answer, why: q.why, trap: q.trap, rubric: q.rubric, pairs: q.pairs, markers: q.markers, src: q.src, flags: q.flags, conf: q.conf, concept: q.concept, topic: q.topic });
