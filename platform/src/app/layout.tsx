import './globals.css';
import type { Metadata, Viewport } from 'next';
import Nav from '@/components/Nav';

export const metadata: Metadata = { title: 'Geology Intelligence · ERSC 2101', description: 'منصة تعلم ذكية لمقرر ERSC 2101 — جامعة السلطان قابوس' };
export const viewport: Viewport = { width: 'device-width', initialScale: 1, themeColor: '#0f5c5c' };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="ar" dir="rtl">
      <body className="min-h-screen">
        <Nav />
        <main className="mx-auto max-w-5xl px-4 pb-24 pt-6 md:pb-12">{children}</main>
      </body>
    </html>
  );
}
