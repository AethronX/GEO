import Link from 'next/link';
export const Card = ({ children, className = '' }: { children: React.ReactNode; className?: string }) =>
  <section className={`rounded-2xl border border-line bg-card p-5 ${className}`}>{children}</section>;
export const H = ({ children, sub }: { children: React.ReactNode; sub?: React.ReactNode }) =>
  <div className="mb-5"><h1 className="text-2xl font-bold">{children}</h1>{sub && <p className="mt-1 text-sm text-muted">{sub}</p>}</div>;
export const Bar = ({ v, tone = 'brand' }: { v: number; tone?: 'brand' | 'amber' | 'bad' }) =>
  <div className="h-2 w-full overflow-hidden rounded-full bg-line" role="progressbar" aria-valuenow={v} aria-valuemin={0} aria-valuemax={100}>
    <div className={`h-full rounded-full ${tone === 'brand' ? 'bg-brand' : tone === 'amber' ? 'bg-amber' : 'bg-bad'}`} style={{ width: `${Math.max(2, v)}%` }} /></div>;
export const Badge = ({ c, children }: { c: 'ok' | 'mid' | 'warn' | 'gen' | 'muted'; children: React.ReactNode }) => {
  const m = { ok: 'bg-ok-soft text-ok', mid: 'bg-brand-soft text-brand', warn: 'bg-amber-soft text-amber', gen: 'bg-[#eee8f6] text-[#5b4a84]', muted: 'bg-line text-muted' }[c];
  return <span className={`inline-block rounded-full px-2.5 py-0.5 text-xs font-medium ${m}`}>{children}</span>;
};
export const Btn = ({ href, children, kind = 'primary' }: { href: string; children: React.ReactNode; kind?: 'primary' | 'ghost' }) =>
  <Link href={href} className={`inline-flex items-center justify-center rounded-xl px-4 py-2.5 text-sm font-medium ${kind === 'primary' ? 'bg-brand text-white hover:opacity-90' : 'border border-line bg-card hover:bg-brand-soft'}`}>{children}</Link>;
export const Empty = ({ children }: { children: React.ReactNode }) => <p className="rounded-xl bg-paper p-4 text-sm text-muted">{children}</p>;
