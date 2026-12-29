import { route } from '@/lib/api';
import { followUp, publicQ } from '@/lib/engine';
export const dynamic = 'force-dynamic';
export const POST = route(async (_c, { qid, exclude }) => { const f = followUp(qid, exclude || []); return f ? publicQ(f) : null; });
