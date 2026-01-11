'use client';

import { Heart } from 'lucide-react';
import { useQuery } from '@tanstack/react-query';
import { getClientMovies } from '@/lib/services/movieQueries.client';
import Link from 'next/link';
import { useSearchParams } from 'next/navigation';
import { motion } from 'framer-motion';

export default function LikedBadge() {
  const searchParams = useSearchParams();
  const isActive = searchParams.get('liked') === 'true';

  const { data } = useQuery({
    queryKey: ['movies-liked-count'],
    queryFn: async () => {
      let allMovies: any[] = [];
      let page = 1;
      let hasMore = true;

      while (hasMore) {
        const response = await getClientMovies(page);
        allMovies = [...allMovies, ...response.results];
        hasMore = response.next !== null;
        page++;
        if (page > 10) break;
      }

      return allMovies.filter(m => m.is_liked_by_current_user).length;
    },
    staleTime: 30000,
  });

  const count = data ?? 0;
  const hasLikes = count > 0;

  return (
    <Link
      href={isActive ? '/' : '/?liked=true'}
      title={isActive ? 'Pokaż wszystkie filmy' : 'Pokaż listę do obejrzenia'}
    >
      <motion.div
        className={`
          relative flex items-center gap-2 px-4 py-2 rounded-xl transition-all duration-300
          ${isActive
            ? 'bg-gradient-to-r from-red-500 to-pink-500 text-white shadow-lg shadow-red-500/25'
            : hasLikes
              ? 'bg-red-50 text-red-600 hover:bg-red-100 hover:shadow-md'
              : 'bg-gray-100 text-gray-400 hover:bg-gray-200 hover:text-gray-600'
          }
        `}
        whileHover={{ scale: 1.05 }}
        whileTap={{ scale: 0.95 }}
      >
        <motion.div
          animate={hasLikes ? { scale: [1, 1.2, 1] } : {}}
          transition={{ duration: 0.3 }}
        >
          <Heart
            className={`w-5 h-5 ${hasLikes || isActive ? 'fill-current' : ''}`}
          />
        </motion.div>
        <span className="text-sm font-semibold tabular-nums">
          {count}
        </span>
        {isActive && (
          <span className="text-xs opacity-80 hidden sm:inline">
            do obejrzenia
          </span>
        )}
      </motion.div>
    </Link>
  );
}
