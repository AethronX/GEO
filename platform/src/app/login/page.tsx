'use client';
import { useState } from 'react';
import { sbBrowser } from '@/lib/supabase/client';
export default function Login() {
  const [mode, setMode] = useState<'in' | 'up'>('in'); const [email, setEmail] = useState(''); const [pw, setPw] = useState('');
  const [msg, setMsg] = useState(''); const [busy, setBusy] = useState(false);
  async function go(e: React.FormEvent) {
    e.preventDefault(); setBusy(true); setMsg(''); const sb = sbBrowser();
    const r = mode === 'in' ? await sb.auth.signInWithPassword({ email, password: pw })
      : await sb.auth.signUp({ email, password: pw, options: { emailRedirectTo: location.origin + '/' } });
    setBusy(false);
    if (r.error) return setMsg(r.error.message === 'Invalid login credentials' ? 'البريد أو كلمة المرور غير صحيحة.' : r.error.message === 'Email not confirmed' ? 'أكّد بريدك أولًا من الرسالة اللي وصلتك.' : r.error.message);
    if (!r.data.session) return setMsg('تم إنشاء الحساب. افتح رسالة التأكيد في بريدك، ثم سجّل الدخول.');
    location.href = '/';
  }
  return (<div className="mx-auto mt-8 max-w-sm">
    <h1 className="text-2xl font-bold">{mode === 'in' ? 'تسجيل الدخول' : 'إنشاء حساب'}</h1>
    <p className="mt-1 text-sm text-muted">تقدّمك ومحاولاتك محفوظة في حسابك على قاعدة بيانات آمنة، ولا يراها غيرك.</p>
    <form onSubmit={go} className="mt-6 space-y-3 rounded-2xl border border-line bg-card p-5">
      <label className="block text-sm">البريد الإلكتروني<input dir="ltr" type="email" required autoComplete="email" value={email} onChange={e => setEmail(e.target.value)} className="mt-1 w-full rounded-xl border border-line px-3 py-2.5" /></label>
      <label className="block text-sm">كلمة المرور<input dir="ltr" type="password" required minLength={8} autoComplete={mode === 'in' ? 'current-password' : 'new-password'} value={pw} onChange={e => setPw(e.target.value)} className="mt-1 w-full rounded-xl border border-line px-3 py-2.5" /></label>
      {msg && <p role="status" className="rounded-lg bg-amber-soft p-2 text-sm text-amber">{msg}</p>}
      <button disabled={busy} className="w-full rounded-xl bg-brand py-3 font-semibold text-white disabled:opacity-50">{busy ? '…' : mode === 'in' ? 'دخول' : 'إنشاء الحساب'}</button>
    </form>
    <button onClick={() => { setMode(mode === 'in' ? 'up' : 'in'); setMsg(''); }} className="mt-4 w-full text-sm text-brand underline">{mode === 'in' ? 'ما عندك حساب؟ أنشئ حسابًا' : 'عندك حساب؟ سجّل الدخول'}</button>
  </div>);
}
