'use client';

import { Heart } from 'lucide-react';
import { useLikeMovie, useUnlikeMovie, QUERY_KEYS } from '@/hooks/useMovies';
import { useQueryClient } from '@tanstack/react-query';
import type { Movie } from '@/types/models';

export default function LikeButton({
  movieSlug,
  initialLiked,
  initialCount
}: {
  movieSlug: string;
  initialLiked: boolean;
  initialCount: number;
}) {
  const queryClient = useQueryClient();
  const likeMutation = useLikeMovie(movieSlug);
  const unlikeMutation = useUnlikeMovie(movieSlug);

  const movie = queryClient.getQueryData<Movie>(QUERY_KEYS.movie(movieSlug));
  const isLiked = movie?.is_liked_by_current_user ?? initialLiked;
  const likesCount = movie?.likes_count ?? initialCount;
  const isPending = likeMutation.isPending || unlikeMutation.isPending;

  const toggleLike = () => {
    if (isLiked) {
      unlikeMutation.mutate();
    } else {
      likeMutation.mutate();
    }
  };

  return (
    <div className="flex items-center gap-4 pt-6 border-t border-gray-100">
      <button
        type="button"
        onClick={toggleLike}
        disabled={isPending}
        className={`flex items-center gap-2 px-6 py-3 rounded-xl font-medium transition-all duration-300 disabled:opacity-50 ${
          isLiked
            ? 'bg-red-50 text-red-600 hover:bg-red-100 scale-100'
            : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
        }`}
      >
        <Heart className={`w-5 h-5 transition-all duration-300 ${isLiked ? 'fill-red-500 text-red-500 scale-110' : ''}`} />
        {isLiked ? 'Na liście' : 'Do obejrzenia'}
      </button>

      <div className="flex items-center gap-2 text-gray-600">
        <Heart className="w-5 h-5 fill-red-500 text-red-500" />
        <span className="font-medium">{likesCount}</span>
      </div>
    </div>
  );
}
