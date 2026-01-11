'use client';

import Link from 'next/link';
import Image from 'next/image';
import { motion } from 'framer-motion';
import { Film, Trash2, Loader2, Calendar, Users, Heart } from 'lucide-react';
import { useDeleteMovie, useLikeMovie, useUnlikeMovie } from '@/hooks/useMovies';
import type { Movie } from '@/types/models';

export default function MovieCard({ movie, index = 0 }: { movie: Movie; index?: number }) {
  const deleteMutation = useDeleteMovie();
  const likeMutation = useLikeMovie(movie.slug);
  const unlikeMutation = useUnlikeMovie(movie.slug);

  const isLiked = movie.is_liked_by_current_user;
  const isPending = likeMutation.isPending || unlikeMutation.isPending;

  const onDelete = (e: React.MouseEvent) => {
    e.preventDefault();
    e.stopPropagation();
    if (!confirm('Czy na pewno chcesz usunąć ten film?')) return;
    deleteMutation.mutate(movie.slug);
  };

  const onToggleLike = (e: React.MouseEvent) => {
    e.preventDefault();
    e.stopPropagation();
    if (isLiked) {
      unlikeMutation.mutate();
    } else {
      likeMutation.mutate();
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3, delay: index * 0.05 }}
      exit={{ opacity: 0, scale: 0.95 }}
      className="h-full"
    >
      <Link
        href={`/movies/${movie.slug}`}
        className="group flex flex-col h-full rounded-2xl bg-white shadow-md shadow-black/5 hover:-translate-y-1 hover:shadow-xl hover:shadow-red-500/10 transition-all duration-300 relative"
      >
        <div className="relative flex items-center justify-center bg-gray-100 aspect-[2/3] rounded-t-2xl overflow-hidden">
          {movie.poster_url ? (
            <Image
              src={movie.poster_url}
              alt={movie.title}
              fill
              className="object-cover"
              sizes="(max-width: 640px) 50vw, (max-width: 768px) 33vw, (max-width: 1024px) 25vw, 16vw"
            />
          ) : (
            <Film className="w-12 h-12 text-gray-400" />
          )}

          {/* Heart button overlay */}
          <button
            onClick={onToggleLike}
            disabled={isPending}
            className={`
              absolute top-2 right-2 p-2 rounded-full transition-all duration-200
              ${isLiked
                ? 'bg-red-500 text-white shadow-lg shadow-red-500/30'
                : 'bg-black/40 text-white opacity-0 group-hover:opacity-100 hover:bg-red-500'
              }
              disabled:opacity-50
            `}
            title={isLiked ? 'Usuń z listy do obejrzenia' : 'Dodaj do obejrzenia'}
          >
            <Heart className={`w-4 h-4 ${isLiked ? 'fill-current' : ''}`} />
          </button>
        </div>

        <div className="flex flex-col flex-1 p-3">
          <h3 className="mb-1 line-clamp-2 text-sm font-semibold text-gray-900 min-h-[2.5rem]">
            {movie.title}
          </h3>

          {movie.director && (
            <p className="text-xs text-gray-600 line-clamp-1 mb-2 flex items-center gap-1 min-h-[1.25rem]">
              <Users className="w-3 h-3 flex-shrink-0" />
              <span className="truncate">{movie.director}</span>
            </p>
          )}

          <div className="flex items-center justify-between mt-auto pt-1">
            <div className="flex items-center gap-2 text-xs text-gray-500">
              {movie.year && (
                <span className="flex items-center gap-1">
                  <Calendar className="w-3 h-3" />
                  {movie.year}
                </span>
              )}
            </div>
          </div>
        </div>

        <button
          onClick={onDelete}
          disabled={deleteMutation.isPending}
          className="absolute bottom-2 right-2 p-1.5 text-gray-400 hover:text-red-500 hover:bg-red-50 rounded opacity-0 group-hover:opacity-100 disabled:opacity-50 transition-opacity"
        >
          {deleteMutation.isPending ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <Trash2 className="w-3.5 h-3.5" />}
        </button>
      </Link>
    </motion.div>
  );
}
