'use client';

import './globals.css';
import { Toaster } from 'react-hot-toast';
import { SessionProvider } from 'next-auth/react';
import { NuqsAdapter } from 'nuqs/adapters/next/app';
import { QueryProvider } from '@/components/providers/QueryProvider';

import { Inter } from 'next/font/google';

const inter = Inter({
  subsets: ['latin'],
  variable: '--font-inter',
});

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="pl" className={inter.variable}>
      <head>
        <title>MovieManiac</title>
      </head>
      <body className="min-h-screen bg-gray-50 font-sans text-gray-900">
        <QueryProvider>
          <SessionProvider basePath="/api/next-auth">
            <NuqsAdapter>
              {children}
              <Toaster position="top-right" />
            </NuqsAdapter>
          </SessionProvider>
        </QueryProvider>
      </body>
    </html>
  );
}