import { route } from '@/lib/api';
export const dynamic = 'force-dynamic';
export const POST = route(async ({ sb, user }, { topic }) => { const r = await sb.from('lesson_progress').upsert({ user_id: user.id, topic, read_at: new Date().toISOString() }); if (r.error) throw new Error(r.error.message); return { ok: true }; });
