'use client';

import { useState } from 'react';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { Star, Send, Loader2 } from 'lucide-react';
import { useAddReview } from '@/hooks/useMovies';
import { reviewSchema, type ReviewFormData } from '@/lib/validations';
import type { Review } from '@/types/models';

interface ReviewSectionProps {
  movieSlug: string;
  initialReviews: Review[];
  averageRating: number | null;
  userHasReviewed: boolean;
}

function StarRating({
  rating,
  onRate,
  readonly = false,
  size = 'md'
}: {
  rating: number;
  onRate?: (rating: number) => void;
  readonly?: boolean;
  size?: 'sm' | 'md' | 'lg';
}) {
  const [hoverRating, setHoverRating] = useState(0);

  const sizeClasses = {
    sm: 'w-4 h-4',
    md: 'w-6 h-6',
    lg: 'w-8 h-8',
  };

  const displayRating = hoverRating > 0 ? hoverRating : rating;

  return (
    <div className="flex gap-1">
      {[1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((star) => (
        <button
          key={star}
          type="button"
          disabled={readonly}
          onClick={(e) => {
            e.preventDefault();
            onRate?.(star);
          }}
          onMouseEnter={() => !readonly && setHoverRating(star)}
          onMouseLeave={() => !readonly && setHoverRating(0)}
          className={`${readonly ? 'cursor-default' : 'cursor-pointer hover:scale-125'} transition-all duration-150`}
        >
          <Star
            className={`${sizeClasses[size]} transition-colors duration-150 ${
              star <= displayRating
                ? 'fill-yellow-400 text-yellow-400'
                : 'text-gray-300 hover:text-yellow-200'
            }`}
          />
        </button>
      ))}
    </div>
  );
}

export default function ReviewSection({ movieSlug, initialReviews, averageRating, userHasReviewed }: ReviewSectionProps) {
  const addReviewMutation = useAddReview(movieSlug);
  const [selectedRating, setSelectedRating] = useState(0);

  const { register, handleSubmit, reset, formState: { errors } } = useForm<ReviewFormData>({
    resolver: zodResolver(reviewSchema),
    defaultValues: { text: '' },
  });

  const onSubmit = (data: ReviewFormData) => {
    if (selectedRating === 0) return;

    addReviewMutation.mutate({ rating: selectedRating, text: data.text }, {
      onSuccess: () => {
        reset();
        setSelectedRating(0);
      },
    });
  };

  return (
    <div className="bg-white rounded-2xl shadow-lg p-8 transition-all duration-300">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-xl font-bold text-gray-900 flex items-center gap-2">
          <Star className="w-5 h-5 text-yellow-500 fill-yellow-500" />
          Recenzje ({initialReviews.length})
        </h2>

        {averageRating !== null && averageRating > 0 ? (
          <div className="flex items-center gap-2 bg-gradient-to-r from-yellow-50 to-orange-50 px-4 py-2 rounded-xl">
            <span className="text-2xl font-bold text-yellow-600">{averageRating.toFixed(1)}</span>
            <span className="text-gray-500 text-sm">/10</span>
          </div>
        ) : (
          <span className="text-gray-400 text-sm">Brak ocen</span>
        )}
      </div>

      {userHasReviewed ? (
        <div className="mb-8 p-4 bg-green-50 border border-green-200 rounded-xl text-green-700 text-sm">
          Już dodałeś swoją recenzję do tego filmu.
        </div>
      ) : (
        <form onSubmit={handleSubmit(onSubmit)} className="mb-8 space-y-4">
          <div className="flex flex-col gap-3">
            <div className="flex items-center gap-4">
              <span className="text-sm font-medium text-gray-700">Twoja ocena:</span>
              <StarRating rating={selectedRating} onRate={setSelectedRating} />
              {selectedRating > 0 && (
                <span className="text-lg font-semibold text-yellow-600">{selectedRating}/10</span>
              )}
            </div>

            <div className="flex gap-3">
              <textarea
                placeholder="Napisz recenzję (opcjonalnie)..."
                className="flex-1 px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-yellow-500 focus:border-transparent resize-none"
                rows={2}
                disabled={addReviewMutation.isPending}
                {...register('text')}
              />
              <button
                type="submit"
                disabled={addReviewMutation.isPending || selectedRating === 0}
                className="px-6 py-3 bg-gradient-to-r from-yellow-500 to-orange-500 text-white rounded-xl font-medium hover:from-yellow-600 hover:to-orange-600 disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2 self-end shadow-lg hover:shadow-xl transition-all"
              >
                {addReviewMutation.isPending ? (
                  <Loader2 className="w-4 h-4 animate-spin" />
                ) : (
                  <>
                    <Send className="w-4 h-4" />
                    <span>Dodaj recenzję</span>
                  </>
                )}
              </button>
            </div>
            {errors.text && (
              <p className="text-sm text-red-600">{errors.text.message}</p>
            )}
          </div>
        </form>
      )}

      {initialReviews.length === 0 ? (
        <p className="text-center text-gray-500 py-8">Brak recenzji. Bądź pierwszy!</p>
      ) : (
        <div className="space-y-4">
          {initialReviews.map((review) => (
            <div
              key={review.id}
              className="p-4 bg-gradient-to-r from-gray-50 to-slate-50 rounded-xl transition-all duration-200 hover:shadow-md"
            >
              <div className="flex items-center justify-between mb-2">
                <div className="flex items-center gap-3">
                  <span className="font-medium text-gray-900">{review.user_email}</span>
                  <div className="flex items-center gap-1 bg-yellow-100 px-2 py-0.5 rounded-full">
                    <Star className="w-3.5 h-3.5 fill-yellow-500 text-yellow-500" />
                    <span className="text-sm font-semibold text-yellow-700">{review.rating}</span>
                  </div>
                </div>
                <span className="text-sm text-gray-500" suppressHydrationWarning>
                  {new Date(review.created_at).toLocaleDateString('pl-PL', {
                    month: 'short',
                    day: 'numeric',
                    hour: '2-digit',
                    minute: '2-digit',
                  })}
                </span>
              </div>
              {review.text && <p className="text-gray-700">{review.text}</p>}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
