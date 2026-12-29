import { route } from '@/lib/api';
import { questions, topics, qById } from '@/lib/content';
import { grade, publicQ, record, reveal } from '@/lib/engine';
export const dynamic = 'force-dynamic';
const MARKS: Record<string, number> = { mcq: 1, tf: 1, fill: 1, multi: 1, match: 3, label: 3, draw: 4, short: 4 };
export const POST = route(async ({ sb, user }, b) => {
  if (b.action === 'start') {
    const ts: number[] = b.topics?.length ? b.topics : topics.map(t => t.n);
    const diff: number[] = b.difficulty?.length ? b.difficulty : [1, 2, 3];
    const pool = questions.filter(q => q.review_status !== 'needs_review' && ts.includes(q.topic) && diff.includes(q.difficulty)).sort(() => Math.random() - 0.5);
    const want = Math.min(b.count || 40, pool.length); const picked: typeof pool = []; const fam = new Set<string>();
    const add = (q?: (typeof pool)[0]) => { if (q && !fam.has(q.family) && picked.length < want) { picked.push(q); fam.add(q.family); return true; } return false; };
    for (const type of ['match', 'label', 'draw', 'short']) add(pool.find(x => x.type === type && !fam.has(x.family)));
    let more = true; while (picked.length < want && more) { more = false; for (const t of ts) if (add(pool.find(x => x.topic === t && !fam.has(x.family)))) more = true; }
    picked.sort(() => Math.random() - 0.5);
    const id = crypto.randomUUID();
    const r = await sb.from('exams').insert({ id, user_id: user.id, minutes: b.minutes || 60, topics: ts, total: picked.length, qids: picked.map(q => q.id) }); if (r.error) throw new Error(r.error.message);
    return { id, minutes: b.minutes || 60, questions: picked.map(q => ({ ...publicQ(q), marks: MARKS[q.type] })) };
  }
  if (b.action === 'save') { // autosave answers + review flags
    const r = await sb.from('exams').update({ answers: b.answers, flagged: b.flagged || [] }).eq('id', b.id); if (r.error) throw new Error(r.error.message); return { ok: true };
  }
  if (b.action === 'grade') { // returns graded paper; self-assessed items need student rubric scores
    const { data: ex } = await sb.from('exams').select('*').eq('id', b.id).single(); if (!ex) throw new Error('exam not found');
    return (ex.qids as string[]).map(id => { const q = qById.get(id)!; const given = (ex.answers || {})[id]; const g = given === undefined ? 0 : grade(q, given);
      return { q: { ...publicQ(q), marks: MARKS[q.type], bloom: q.bloom }, given, answered: given !== undefined, credit: g, ...reveal(q) }; });
  }
  if (b.action === 'finish') {
    const { data: ex } = await sb.from('exams').select('*').eq('id', b.id).single(); if (!ex) throw new Error('exam not found'); if (ex.finished) return ex.report;
    const self: Record<string, number> = b.self || {}; let got = 0, total = 0;
    const byTopic: Record<string, [number, number]> = {}, byBloom: Record<string, [number, number]> = {}, byType: Record<string, [number, number]> = {};
    for (const id of ex.qids as string[]) {
      const q = qById.get(id)!; const given = (ex.answers || {})[id]; const m = MARKS[q.type];
      const g = given === undefined ? 0 : (grade(q, given) ?? Math.max(0, Math.min(1, self[id] ?? 0)));
      got += g * m; total += m;
      for (const [map, k] of [[byTopic, String(q.topic)], [byBloom, q.bloom || 'remember'], [byType, q.type]] as const) { const v = (map[k] ||= [0, 0]); v[0] += g * m; v[1] += m; }
      if (given !== undefined) await record(sb, { qid: id, given, correct: g >= 0.75, mode: 'exam', examId: b.id, confidence: 2, error: g >= 0.75 ? null : 'unclassified' });
    }
    const lost = (m: Record<string, [number, number]>) => Object.entries(m).map(([k, [a, t]]) => ({ k, got: +a.toFixed(1), total: t, lost: +(t - a).toFixed(1), pct: Math.round(100 * a / t) })).sort((x, y) => y.lost - x.lost);
    const report = { score: Math.round(100 * got / total), got: +got.toFixed(1), total, byTopic: lost(byTopic), byBloom: lost(byBloom), byType: lost(byType),
      unanswered: (ex.qids as string[]).filter(id => (ex.answers || {})[id] === undefined).length };
    await sb.from('exams').update({ finished: new Date().toISOString(), score: report.score, report }).eq('id', b.id);
    return report;
  }
  throw new Error('bad action');
});
