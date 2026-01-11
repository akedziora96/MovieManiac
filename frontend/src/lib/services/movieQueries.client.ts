import { clientHttpClient } from '@/lib/http/client';
import { API_ENDPOINTS } from '@/lib/api-endpoints';
import type { Movie, MoviesListResponse } from '@/types/models';

export async function getClientMovies(page = 1): Promise<MoviesListResponse> {
  return await clientHttpClient.get<MoviesListResponse>(
    API_ENDPOINTS.movies.list(page)
  );
}

export async function getClientMovie(slug: string): Promise<Movie> {
  return await clientHttpClient.get<Movie>(
    API_ENDPOINTS.movies.detail(slug)
  );
}
