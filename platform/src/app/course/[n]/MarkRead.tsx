'use client';
import { useState } from 'react';
export default function MarkRead({ topic }: { topic: number }) {
  const [done, setDone] = useState(false);
  return <button type="button" disabled={done} onClick={async () => { await fetch('/api/lesson', { method: 'POST', body: JSON.stringify({ topic }) }); setDone(true); }}
    className="w-full rounded-xl border border-brand py-3 font-semibold text-brand disabled:bg-brand-soft">{done ? 'تم تسجيل قراءة الدرس ✓' : 'أنهيت قراءة الدرس'}</button>;
}
