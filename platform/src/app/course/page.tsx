import Link from 'next/link';
import { topics, STATUS_LABEL, questions } from '@/lib/content';
import { H, Badge } from '@/components/ui';
export default function Course() {
  return (<div><H sub="مرتّبة حسب الكورس أوتلاين الرسمي. لا يوجد Topic 11 (الأسبوع 11 رحلة ميدانية).">مواضيع المقرر</H>
    <div className="grid gap-3 md:grid-cols-2">{topics.map(t => { const s = STATUS_LABEL[t.status]; return (
      <Link key={t.n} href={`/course/${t.n}`} className="rounded-2xl border border-line bg-card p-4 hover:border-brand">
        <div className="flex items-start justify-between gap-3"><div><span className="ltr text-xs text-muted">Topic {t.n} · Tarbuck {t.sec}</span><h2 className="font-bold">{t.ar}</h2><p className="ltr text-sm text-muted">{t.en}</p></div>
          {t.priority === 1 && <Badge c="warn">أولوية 1</Badge>}</div>
        <div className="mt-3 flex flex-wrap gap-2"><Badge c={s.c}>{s.t}</Badge><Badge c="muted">{questions.filter(q => q.topic === t.n).length} سؤال</Badge></div></Link>); })}</div></div>);
}
