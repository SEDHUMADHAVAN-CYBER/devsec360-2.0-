import Link from 'next/link';
import { ReactNode } from 'react';

export function Layout({ children }: { children: ReactNode }) {
  return (
    <div className="min-h-screen">
      <nav className="border-b border-slate-800 p-4">
        <div className="mx-auto flex max-w-6xl gap-6 text-sm">
          <Link href="/">Dashboard</Link>
          <Link href="/search">Search</Link>
          <Link href="/dock">Docking</Link>
        </div>
      </nav>
      <main className="mx-auto max-w-6xl p-6">{children}</main>
    </div>
  );
}
