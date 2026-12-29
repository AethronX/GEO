import { NextResponse } from 'next/server';
import { select, publicQ } from '@/lib/engine';
export const dynamic = 'force-dynamic';
export async function POST(req: Request) {
  const b = await req.json();
  const qs = await select({ topics: b.topics, types: b.types, count: Math.min(100, b.count || 15), mode: b.mode || 'adaptive' });
  return NextResponse.json(qs.map(publicQ));
}
