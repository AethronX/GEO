import { Suspense } from 'react';
import { topics } from '@/lib/content';
import Practice from './Practice';
export default function Page() { return <Suspense><Practice topics={topics.map(t => ({ n: t.n, ar: t.ar }))} /></Suspense>; }
