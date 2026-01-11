import { Suspense } from 'react';
import { redirect } from 'next/navigation';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';
import { getMovies } from '@/lib/services/movieQueries';
import { ConnectionError } from '@/lib/server-client';
import MovieCard from '@/components/movies/MovieCard';
import MoviesHeader from '@/components/movies/MoviesHeader';
import MoviesPagination from '@/components/movies/MoviesPagination';
import MovieEmptyState from '@/components/movies/MovieEmptyState';
import { AlertCircle } from 'lucide-react';
import { API_BASE_URL } from '@/lib/config';

const PAGE_SIZE = 20;

export default async function Home({ searchParams }: { searchParams: Promise<{ page?: string; liked?: string }> }) {
  const session = await getServerSession(authOptions);

  if (!session) {
    redirect('/login');
  }

  // If token refresh failed, logout and redirect
  if (session.error === 'RefreshAccessTokenError') {
    redirect('/login');
  }

  const { page, liked } = await searchParams;
  const currentPage = Number(page) || 1;
  const showOnlyLiked = liked === 'true';

  let data;
  let connectionError = false;

  try {
    data = await getMovies(currentPage);
  } catch (error) {
    if (error instanceof ConnectionError) {
      connectionError = true;
    }
  }

  let movies = data?.results || [];

  // Filter to show only liked movies if requested
  if (showOnlyLiked) {
    movies = movies.filter(m => m.is_liked_by_current_user);
  }

  const totalPages = Math.ceil((data?.count || 0) / PAGE_SIZE) || 1;

  return (
    <div className="space-y-6">
      <MoviesHeader />

      {connectionError && (
        <div className="bg-red-50 border border-red-200 rounded-lg p-4 flex items-start gap-3">
          <AlertCircle className="w-5 h-5 text-red-600 mt-0.5 flex-shrink-0" />
          <div>
            <h3 className="font-semibold text-red-900 mb-1">
              Brak połączenia z serwerem
            </h3>
            <p className="text-red-700 text-sm">
              Nie można połączyć się z backendem. Upewnij się, że serwer działa pod adresem{' '}
              <code className="bg-red-100 px-1 rounded">{API_BASE_URL}</code>
            </p>
          </div>
        </div>
      )}

      {!connectionError && movies.length === 0 ? (
        <MovieEmptyState />
      ) : (
        <>
          <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 xl:grid-cols-6 gap-4">
            {movies.map((movie, index) => (
              <MovieCard key={movie.slug} movie={movie} index={index} />
            ))}
          </div>

          <Suspense fallback={null}>
            <MoviesPagination currentPage={currentPage} totalPages={totalPages} />
          </Suspense>
        </>
      )}
    </div>
  );
}
