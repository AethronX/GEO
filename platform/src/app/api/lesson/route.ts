import { NextResponse } from 'next/server';
import { db } from '@/lib/db';
export const dynamic = 'force-dynamic';
export async function POST(req: Request) {
  const { topic, score } = await req.json(); const d = await db();
  await d.run('DELETE FROM lesson_progress WHERE topic = ?', [topic]);
  await d.run('INSERT INTO lesson_progress (topic, read_ts, retrieval_score) VALUES (?,?,?)', [topic, Date.now(), score ?? null]);
  return NextResponse.json({ ok: true });
}
