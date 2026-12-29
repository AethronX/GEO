import { route } from '@/lib/api';
import { qById } from '@/lib/content';
import { grade, reveal } from '@/lib/engine';
export const dynamic = 'force-dynamic';
export const POST = route(async (_c, { qid, given }) => { const q = qById.get(qid); if (!q) throw new Error('unknown question'); const g = grade(q, given); return { correct: g === null ? null : g === 1, credit: g, ...reveal(q) }; });
