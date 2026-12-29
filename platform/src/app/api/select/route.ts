import { route } from '@/lib/api';
import { select, publicQ } from '@/lib/engine';
export const dynamic = 'force-dynamic';
export const POST = route(async ({ sb }, b) => (await select(sb, { topics: b.topics, types: b.types, count: Math.min(60, b.count || 15), mode: b.mode || 'adaptive' }))
  .map(x => ({ ...publicQ(x.q), why_selected: Object.fromEntries(Object.entries(x.sig).map(([k, v]) => [k, +(v as number).toFixed(2)])) })));
