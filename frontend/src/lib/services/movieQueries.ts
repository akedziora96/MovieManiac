import { serverHttpClient, HttpError, ConnectionError } from '@/lib/server-client';
import { API_ENDPOINTS } from '@/lib/api-endpoints';
import type { Movie, MoviesListResponse } from '@/types/models';

export async function getMovies(page = 1): Promise<MoviesListResponse | null> {
  try {
    return await serverHttpClient.get<MoviesListResponse>(
      API_ENDPOINTS.movies.list(page),
      { cache: 'no-store' }
    );
  } catch (error) {
    if (error instanceof HttpError && error.status === 401) {
      return { count: 0, next: null, previous: null, results: [] };
    }
    if (error instanceof ConnectionError) {
      throw error;
    }
    return null;
  }
}

export async function getMovie(slug: string): Promise<Movie | null> {
  try {
    return await serverHttpClient.get<Movie>(
      API_ENDPOINTS.movies.detail(slug),
      { cache: 'no-store' }
    );
  } catch (error) {
    if (error instanceof ConnectionError) {
      throw error;
    }
    return null;
  }
}
