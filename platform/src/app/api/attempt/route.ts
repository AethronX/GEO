import { NextResponse } from 'next/server';
import { qById } from '@/lib/content';
import { grade, record } from '@/lib/engine';
export const dynamic = 'force-dynamic';
export async function POST(req: Request) {
  const b = await req.json(); const q = qById.get(b.qid);
  if (!q) return NextResponse.json({ error: 'unknown question' }, { status: 404 });
  const auto = grade(q, b.given);
  // Auto-gradable answers are graded on the server; the student may override only a fill-in (spelling variants).
  const correct = auto === null || (q.type === 'fill' && b.override) ? !!b.selfCorrect : auto;
  const r = await record({ qid: b.qid, given: b.given, correct, seconds: b.seconds, confidence: b.confidence, error: b.error, mode: b.mode, examId: b.examId });
  return NextResponse.json({ correct, ...r });
}
