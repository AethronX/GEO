import { route } from '@/lib/api';
import { qById } from '@/lib/content';
import { grade, record } from '@/lib/engine';
export const dynamic = 'force-dynamic';
export const POST = route(async ({ sb }, b) => {
  const q = qById.get(b.qid); if (!q) throw new Error('unknown question');
  const g = grade(q, b.given);
  // Server grades objective types; the student can only self-assess draw/short and accept a spelling variant on fill-ins.
  const correct = g === null ? !!b.selfCorrect : g === 1 || (q.type === 'fill' && !!b.override);
  let error = b.error as string | null; if (!correct && (b.confidence ?? 2) === 3 && (!error || error === 'unclassified')) error = 'hc_misconception';
  return { correct, ...(await record(sb, { qid: b.qid, given: b.given, correct, seconds: b.seconds, confidence: b.confidence, error, mode: b.mode, examId: b.examId })) };
});
