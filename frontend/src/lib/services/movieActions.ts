'use server';

import { revalidatePath } from 'next/cache';
import { serverHttpClient } from '@/lib/server-client';
import { API_ENDPOINTS } from '@/lib/api-endpoints';

export async function importMoviesByDirector(director: string) {
  await serverHttpClient.post(API_ENDPOINTS.movies.importByDirector, { director });
  revalidatePath('/');
}

export async function deleteMovie(slug: string) {
  await serverHttpClient.delete(API_ENDPOINTS.movies.detail(slug));
  revalidatePath('/');
}

export async function likeMovie(slug: string) {
  await serverHttpClient.put(API_ENDPOINTS.movies.like(slug));
  revalidatePath(`/movies/${slug}`);
}

export async function unlikeMovie(slug: string) {
  await serverHttpClient.delete(API_ENDPOINTS.movies.unlike(slug));
  revalidatePath(`/movies/${slug}`);
}

export async function addReview(slug: string, rating: number, text: string = '') {
  await serverHttpClient.post(API_ENDPOINTS.movies.reviews(slug), { rating, text });
  revalidatePath(`/movies/${slug}`);
}
