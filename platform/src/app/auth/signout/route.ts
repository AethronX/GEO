import { NextResponse } from 'next/server';
import { sbServer } from '@/lib/supabase/server';
export async function POST(req: Request) { const sb = await sbServer(); await sb.auth.signOut(); return NextResponse.redirect(new URL('/login', req.url), { status: 303 }); }
