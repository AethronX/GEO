import { NextResponse } from 'next/server';
import { qById } from '@/lib/content';
import { grade, reveal } from '@/lib/engine';
export const dynamic = 'force-dynamic';
export async function POST(req: Request) {
  const { qid, given } = await req.json(); const q = qById.get(qid);
  if (!q) return NextResponse.json({ error: 'unknown question' }, { status: 404 });
  return NextResponse.json({ correct: grade(q, given), ...reveal(q) });
}
