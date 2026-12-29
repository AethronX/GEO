import { Suspense } from 'react';
import { topics } from '@/lib/content';
import Exam from './Exam';
export default function Page() { return <Suspense><Exam topics={topics.map(t => ({ n: t.n, ar: t.ar }))} /></Suspense>; }
