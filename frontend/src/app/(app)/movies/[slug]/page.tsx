import { notFound } from 'next/navigation';
import { getMovie } from '@/lib/services/movieQueries';
import { ConnectionError } from '@/lib/server-client';
import MovieDetailContent from '@/components/movies/MovieDetailContent';
import { AlertCircle } from 'lucide-react';
import { API_BASE_URL } from '@/lib/config';

export default async function MovieDetailPage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;

  let movie;
  let connectionError = false;

  try {
    movie = await getMovie(slug);
  } catch (error) {
    if (error instanceof ConnectionError) {
      connectionError = true;
    }
  }

  if (!movie && !connectionError) notFound();

  if (connectionError) {
    return (
      <div className="max-w-3xl mx-auto">
        <div className="bg-red-50 border border-red-200 rounded-lg p-6 flex items-start gap-3">
          <AlertCircle className="w-6 h-6 text-red-600 mt-0.5 flex-shrink-0" />
          <div>
            <h3 className="font-semibold text-red-900 mb-2 text-lg">
              Brak połączenia z serwerem
            </h3>
            <p className="text-red-700">
              Nie można połączyć się z backendem. Upewnij się, że serwer działa pod adresem{' '}
              <code className="bg-red-100 px-1 rounded">{API_BASE_URL || 'http://localhost:8000'}</code>
            </p>
          </div>
        </div>
      </div>
    );
  }

  return <MovieDetailContent movie={movie!} slug={slug} />;
}
