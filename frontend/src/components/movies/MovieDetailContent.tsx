'use client';

import Image from 'next/image';
import Link from 'next/link';
import { motion } from 'framer-motion';
import { ArrowLeft, Film, Calendar, Clock, Star, Globe, Users, DollarSign, TrendingUp } from 'lucide-react';
import LikeButton from '@/components/movies/LikeButton';
import ReviewSection from '@/components/movies/ReviewSection';
import type { Movie } from '@/types/models';

const fadeInUp = {
  initial: { opacity: 0, y: 20 },
  animate: { opacity: 1, y: 0 },
  transition: { duration: 0.4 },
};

const stagger = {
  animate: {
    transition: {
      staggerChildren: 0.1,
    },
  },
};

function formatRuntime(minutes?: number): string {
  if (!minutes) return '';
  const hours = Math.floor(minutes / 60);
  const mins = minutes % 60;
  return hours > 0 ? `${hours}h ${mins}min` : `${mins}min`;
}

function formatMoney(amount?: number): string {
  if (!amount) return '';
  if (amount >= 1_000_000_000) return `$${(amount / 1_000_000_000).toFixed(1)}B`;
  if (amount >= 1_000_000) return `$${(amount / 1_000_000).toFixed(0)}M`;
  return `$${amount.toLocaleString()}`;
}

function formatDate(dateStr?: string): string {
  if (!dateStr) return '';
  const date = new Date(dateStr);
  return date.toLocaleDateString('pl-PL', { day: 'numeric', month: 'long', year: 'numeric' });
}

const languageNames: Record<string, string> = {
  en: 'Angielski',
  pl: 'Polski',
  fr: 'Francuski',
  de: 'Niemiecki',
  es: 'Hiszpański',
  it: 'Włoski',
  ja: 'Japoński',
  ko: 'Koreański',
  zh: 'Chiński',
  ru: 'Rosyjski',
};

export default function MovieDetailContent({ movie, slug }: { movie: Movie; slug: string }) {
  return (
    <motion.div
      className="max-w-5xl mx-auto space-y-6"
      variants={stagger}
      initial="initial"
      animate="animate"
    >
      <motion.div variants={fadeInUp}>
        <Link href="/" className="inline-flex items-center gap-2 text-gray-600 hover:text-gray-900 transition-colors">
          <ArrowLeft className="w-4 h-4" />
          Wróć do kolekcji
        </Link>
      </motion.div>

      {/* Hero section with poster and main info */}
      <motion.div
        variants={fadeInUp}
        className="bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 rounded-2xl shadow-2xl overflow-hidden"
      >
        <div className="md:flex">
          {/* Poster */}
          <div className="md:w-1/3 p-6 flex items-center justify-center">
            {movie.poster_url ? (
              <motion.div
                initial={{ opacity: 0, scale: 0.9 }}
                animate={{ opacity: 1, scale: 1 }}
                transition={{ duration: 0.5 }}
                className="relative"
              >
                <Image
                  src={movie.poster_url}
                  alt={movie.title}
                  width={280}
                  height={420}
                  className="rounded-xl shadow-2xl ring-1 ring-white/10"
                  priority
                />
              </motion.div>
            ) : (
              <div className="w-[280px] h-[420px] bg-slate-700/50 rounded-xl flex items-center justify-center ring-1 ring-white/10">
                <Film className="w-20 h-20 text-slate-500" />
              </div>
            )}
          </div>

          {/* Main info */}
          <div className="md:w-2/3 p-8 flex flex-col justify-center">
            {/* Tagline */}
            {movie.tagline && (
              <p className="text-amber-400 italic text-lg mb-2">&ldquo;{movie.tagline}&rdquo;</p>
            )}

            <h1 className="text-4xl font-bold text-white mb-2">{movie.title}</h1>

            {/* Year and runtime */}
            <div className="flex items-center gap-4 text-slate-300 mb-4">
              {movie.year && <span>{movie.year}</span>}
              {movie.runtime && movie.runtime > 0 && (
                <>
                  <span className="text-slate-600">|</span>
                  <span className="flex items-center gap-1">
                    <Clock className="w-4 h-4" />
                    {formatRuntime(movie.runtime)}
                  </span>
                </>
              )}
              {movie.original_language && (
                <>
                  <span className="text-slate-600">|</span>
                  <span className="flex items-center gap-1">
                    <Globe className="w-4 h-4" />
                    {languageNames[movie.original_language] || movie.original_language.toUpperCase()}
                  </span>
                </>
              )}
            </div>

            {/* Rating - our average from reviews */}
            <div className="flex items-center gap-2 mb-4">
              <div className="flex items-center gap-1 bg-amber-500/20 px-3 py-1 rounded-full">
                <Star className="w-5 h-5 text-amber-400 fill-amber-400" />
                {movie.average_rating !== null && movie.average_rating > 0 ? (
                  <>
                    <span className="text-amber-400 font-bold text-lg">
                      {movie.average_rating.toFixed(1)}
                    </span>
                    <span className="text-amber-400/70 text-sm">/ 10</span>
                  </>
                ) : (
                  <span className="text-amber-400/70 text-sm">Brak ocen</span>
                )}
              </div>
            </div>

            {/* Genres */}
            {movie.genres && movie.genres.length > 0 && (
              <div className="flex flex-wrap gap-2 mb-6">
                {movie.genres.map((genre) => (
                  <span
                    key={genre}
                    className="px-3 py-1 bg-white/10 text-white text-sm rounded-full backdrop-blur-sm"
                  >
                    {genre}
                  </span>
                ))}
              </div>
            )}

            {/* Director */}
            {movie.director && (
              <p className="text-slate-300 mb-4">
                <span className="text-slate-500">Reżyseria:</span>{' '}
                <span className="text-white font-medium">{movie.director}</span>
              </p>
            )}

            {/* Like button */}
            <div className="mt-2">
              <LikeButton
                movieSlug={slug}
                initialLiked={movie.is_liked_by_current_user}
                initialCount={movie.likes_count}
              />
            </div>
          </div>
        </div>
      </motion.div>

      {/* Overview and details grid */}
      <div className="grid md:grid-cols-3 gap-6">
        {/* Overview - takes 2 columns */}
        <motion.div
          variants={fadeInUp}
          className="md:col-span-2 bg-white rounded-xl shadow-lg p-6"
        >
          <h2 className="text-xl font-bold text-gray-900 mb-4">Opis</h2>
          {movie.overview ? (
            <p className="text-gray-700 leading-relaxed">{movie.overview}</p>
          ) : (
            <p className="text-gray-400 italic">Brak opisu dla tego filmu.</p>
          )}
        </motion.div>

        {/* Stats card */}
        <motion.div
          variants={fadeInUp}
          className="bg-white rounded-xl shadow-lg p-6 space-y-4"
        >
          <h2 className="text-xl font-bold text-gray-900 mb-4">Informacje</h2>

          {movie.release_date && (
            <div className="flex items-start gap-3">
              <Calendar className="w-5 h-5 text-indigo-500 mt-0.5" />
              <div>
                <p className="text-sm text-gray-500">Data premiery</p>
                <p className="text-gray-900 font-medium">{formatDate(movie.release_date)}</p>
              </div>
            </div>
          )}

          {movie.budget && movie.budget > 0 && (
            <div className="flex items-start gap-3">
              <DollarSign className="w-5 h-5 text-green-500 mt-0.5" />
              <div>
                <p className="text-sm text-gray-500">Budżet</p>
                <p className="text-gray-900 font-medium">{formatMoney(movie.budget)}</p>
              </div>
            </div>
          )}

          {movie.revenue && movie.revenue > 0 && (
            <div className="flex items-start gap-3">
              <TrendingUp className="w-5 h-5 text-emerald-500 mt-0.5" />
              <div>
                <p className="text-sm text-gray-500">Przychód</p>
                <p className="text-gray-900 font-medium">{formatMoney(movie.revenue)}</p>
              </div>
            </div>
          )}

          {(!movie.release_date && !movie.budget && !movie.revenue) && (
            <p className="text-gray-400 italic text-sm">Brak dodatkowych informacji.</p>
          )}
        </motion.div>
      </div>

      {/* Cast section */}
      {movie.cast && movie.cast.length > 0 && (
        <motion.div
          variants={fadeInUp}
          className="bg-white rounded-xl shadow-lg p-6"
        >
          <h2 className="text-xl font-bold text-gray-900 mb-4 flex items-center gap-2">
            <Users className="w-5 h-5 text-gray-400" />
            Obsada
          </h2>
          <div className="flex flex-wrap gap-2">
            {movie.cast.map((actor, index) => (
              <span
                key={index}
                className="px-4 py-2 bg-gradient-to-r from-slate-100 to-slate-50 text-slate-700 rounded-lg text-sm font-medium border border-slate-200"
              >
                {actor}
              </span>
            ))}
          </div>
        </motion.div>
      )}

      {/* Reviews */}
      <motion.div variants={fadeInUp}>
        <ReviewSection
          movieSlug={slug}
          initialReviews={movie.reviews}
          averageRating={movie.average_rating}
          userHasReviewed={movie.user_has_reviewed ?? false}
        />
      </motion.div>
    </motion.div>
  );
}
