import { NextResponse } from 'next/server';
import { db } from '@/lib/db';
import { questions, topics } from '@/lib/content';
import { publicQ } from '@/lib/engine';
export const dynamic = 'force-dynamic';
// POST {action:'start', minutes, count, topics?} → balanced paper across topics and types
// POST {action:'finish', id, score, total}
export async function POST(req: Request) {
  const b = await req.json(); const d = await db();
  if (b.action === 'start') {
    const ts: number[] = b.topics?.length ? b.topics : topics.map(t => t.n);
    const pool = questions.filter(q => ts.includes(q.topic)).sort(() => Math.random() - 0.5);
    const picked: typeof pool = []; const want = Math.min(b.count || 40, pool.length);
    // round-robin by topic, then ensure every question type present when available
    const byT = new Map(ts.map(t => [t, pool.filter(q => q.topic === t)]));
    for (const type of ['match', 'label', 'draw', 'short']) { const q = pool.find(x => x.type === type && !picked.includes(x)); if (q && picked.length < want) picked.push(q); }
    while (picked.length < want) { let added = false; for (const t of ts) { const q = byT.get(t)!.find(x => !picked.includes(x)); if (q && picked.length < want) { picked.push(q); added = true; } } if (!added) break; }
    const id = 'X' + Date.now().toString(36);
    await d.run('INSERT INTO exams (id, started, minutes, topics, total, qids) VALUES (?,?,?,?,?,?)', [id, Date.now(), b.minutes || 60, JSON.stringify(ts), picked.length, JSON.stringify(picked.map(q => q.id))]);
    return NextResponse.json({ id, minutes: b.minutes || 60, questions: picked.map(publicQ) });
  }
  if (b.action === 'finish') { await d.run('UPDATE exams SET finished=?, score=? WHERE id=?', [Date.now(), b.score, b.id]); return NextResponse.json({ ok: true }); }
  return NextResponse.json({ error: 'bad action' }, { status: 400 });
}
