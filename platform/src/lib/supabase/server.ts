import { createServerClient } from '@supabase/ssr';
import { cookies } from 'next/headers';
export const SB_URL = process.env.NEXT_PUBLIC_SUPABASE_URL!;
export const SB_KEY = process.env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY!;
/** Per-request client acting as the signed-in user, so Row Level Security applies to every query. */
export async function sbServer() {
  const store = await cookies();
  return createServerClient(SB_URL, SB_KEY, { cookies: {
    getAll: () => store.getAll(),
    setAll: (list) => { try { list.forEach(({ name, value, options }) => store.set(name, value, options)); } catch { /* server component: middleware refreshes */ } },
  } });
}
export async function requireUser() {
  const sb = await sbServer(); const { data } = await sb.auth.getUser();
  if (!data.user) throw new Response('unauthorized', { status: 401 });
  return { sb, user: data.user };
}
