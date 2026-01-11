'use client';

import dynamic from 'next/dynamic';

const ImportForm = dynamic(() => import('./ImportForm'), { ssr: false });

export default function MoviesHeader() {
  return (
    <div className="flex items-center justify-between">
      <h1 className="text-3xl font-bold text-gray-900">Moje filmy</h1>
      <ImportForm />
    </div>
  );
}
