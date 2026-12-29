'use client';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
const items = [
  { href: '/', t: 'الرئيسية', i: '◎' }, { href: '/course', t: 'المقرر', i: '▤' }, { href: '/practice', t: 'تدريب', i: '✎' },
  { href: '/exam', t: 'اختبار', i: '⏱' }, { href: '/analytics', t: 'التحليل', i: '▥' },
];
export default function Nav() {
  const p = usePathname();
  const active = (h: string) => (h === '/' ? p === '/' : p.startsWith(h));
  return (<>
    <header className="sticky top-0 z-20 border-b border-line bg-paper/90 backdrop-blur">
      <div className="mx-auto flex max-w-5xl items-center justify-between px-4 py-3">
        <Link href="/" className="flex items-center gap-2">
          <span className="grid h-8 w-8 place-items-center rounded-lg bg-brand text-sm font-bold text-white">G</span>
          <span className="leading-tight"><b className="block text-[15px]">Geology Intelligence</b><span className="text-xs text-muted ltr">ERSC 2101 · SQU</span></span>
        </Link>
        <nav className="hidden gap-1 md:flex">
          {items.map(x => <Link key={x.href} href={x.href} className={`rounded-lg px-3 py-1.5 text-sm ${active(x.href) ? 'bg-brand text-white' : 'text-muted hover:bg-brand-soft hover:text-ink'}`}>{x.t}</Link>)}
          <Link href="/mistakes" className={`rounded-lg px-3 py-1.5 text-sm ${active('/mistakes') ? 'bg-brand text-white' : 'text-muted hover:bg-brand-soft'}`}>أخطائي</Link>
        </nav>
        {p !== '/login' && <form action="/auth/signout" method="post"><button className="rounded-lg px-2 py-1.5 text-xs text-muted hover:bg-bad-soft hover:text-bad">خروج</button></form>}
      </div>
    </header>
    <nav className="fixed inset-x-0 bottom-0 z-20 grid grid-cols-5 border-t border-line bg-card md:hidden" aria-label="التنقل">
      {items.map(x => <Link key={x.href} href={x.href} className={`flex flex-col items-center py-2 text-[11px] ${active(x.href) ? 'text-brand font-bold' : 'text-muted'}`}><span className="text-lg leading-none">{x.i}</span>{x.t}</Link>)}
    </nav>
  </>);
}
