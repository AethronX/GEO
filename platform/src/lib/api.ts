import { NextResponse } from 'next/server';
import { requireUser } from './supabase/server';
export function route(fn: (ctx: Awaited<ReturnType<typeof requireUser>>, body: any) => Promise<unknown>) {
  return async (req: Request) => {
    try { const ctx = await requireUser(); const body = req.method === 'POST' ? await req.json().catch(() => ({})) : {}; return NextResponse.json(await fn(ctx, body)); }
    catch (e) { if (e instanceof Response) return NextResponse.json({ error: 'unauthorized' }, { status: 401 }); return NextResponse.json({ error: (e as Error).message }, { status: 500 }); }
  };
}
