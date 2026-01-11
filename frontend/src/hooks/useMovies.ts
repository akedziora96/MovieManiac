import { useSession } from 'next-auth/react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { getClientMovies, getClientMovie } from '@/lib/services/movieQueries.client';
import { importMoviesByDirector, deleteMovie, likeMovie, unlikeMovie, addReview } from '@/lib/services/movieActions';
import { ConnectionError } from '@/lib/http/core';
import toast from 'react-hot-toast';

export const QUERY_KEYS = {
  movies: (page: number) => ['movies', page] as const,
  movie: (slug: string) => ['movie', slug] as const,
};

export function useMovies(page: number) {
  const { status } = useSession();
  return useQuery({
    queryKey: QUERY_KEYS.movies(page),
    queryFn: () => getClientMovies(page),
    enabled: status === 'authenticated',
  });
}

export function useMovie(slug: string) {
  const { status } = useSession();
  return useQuery({
    queryKey: QUERY_KEYS.movie(slug),
    queryFn: () => getClientMovie(slug),
    enabled: !!slug && status === 'authenticated',
  });
}

export function useImportMoviesByDirector() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: importMoviesByDirector,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['movies'] });
      toast.success('Filmy reżysera zaimportowane');
    },
    onError: (error) => {
      if (error instanceof ConnectionError) {
        toast.error('Nie można połączyć się z serwerem.');
      } else {
        toast.error('Błąd importu filmów reżysera');
      }
    },
  });
}

export function useDeleteMovie() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: deleteMovie,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['movies'] });
      toast.success('Film usunięty');
    },
    onError: (error) => {
      if (error instanceof ConnectionError) {
        toast.error('Nie można połączyć się z serwerem.');
      } else {
        toast.error('Błąd usuwania filmu');
      }
    },
  });
}

function useToggleLike(slug: string, shouldLike: boolean) {
  const queryClient = useQueryClient();
  const mutationFn = shouldLike ? () => likeMovie(slug) : () => unlikeMovie(slug);
  const increment = shouldLike ? 1 : -1;

  return useMutation({
    mutationFn,
    onMutate: async () => {
      await queryClient.cancelQueries({ queryKey: QUERY_KEYS.movie(slug) });
      const previousMovie = queryClient.getQueryData(QUERY_KEYS.movie(slug));

      queryClient.setQueryData(QUERY_KEYS.movie(slug), (old: any) => {
        if (!old) return old;
        return {
          ...old,
          is_liked_by_current_user: shouldLike,
          likes_count: old.likes_count + increment,
        };
      });

      return { previousMovie };
    },
    onError: (error, _vars, context) => {
      if (context?.previousMovie) {
        queryClient.setQueryData(QUERY_KEYS.movie(slug), context.previousMovie);
      }
      if (error instanceof ConnectionError) {
        toast.error('Nie można połączyć się z serwerem. Sprawdź czy backend działa.');
      } else {
        toast.error(shouldLike ? 'Błąd dodawania polubienia' : 'Błąd usuwania polubienia');
      }
    },
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: QUERY_KEYS.movie(slug) });
      queryClient.invalidateQueries({ queryKey: ['movies'] });
      queryClient.invalidateQueries({ queryKey: ['movies-liked-count'] });
    },
  });
}

export function useLikeMovie(slug: string) {
  return useToggleLike(slug, true);
}

export function useUnlikeMovie(slug: string) {
  return useToggleLike(slug, false);
}

export function useAddReview(slug: string) {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: ({ rating, text }: { rating: number; text?: string }) => addReview(slug, rating, text),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: QUERY_KEYS.movie(slug) });
      queryClient.invalidateQueries({ queryKey: ['movies'] });
      toast.success('Recenzja dodana');
    },
    onError: (error) => {
      if (error instanceof ConnectionError) {
        toast.error('Nie można połączyć się z serwerem. Sprawdź czy backend działa.');
      } else {
        toast.error('Błąd dodawania recenzji');
      }
    },
  });
}
