export interface Review {
  id: number;
  rating: number;
  text: string;
  user_email: string;
  created_at: string;
}

export interface Movie {
  id: number;
  slug: string;
  tmdb_id: number;
  title: string;
  year?: string;
  overview?: string;
  director?: string;
  poster_url?: string;
  vote_average?: number;
  likes_count: number;
  is_liked_by_current_user: boolean;
  average_rating: number | null;
  reviews: Review[];
  user_has_reviewed?: boolean;
  // Extended details
  runtime?: number;
  genres?: string[];
  tagline?: string;
  release_date?: string;
  original_language?: string;
  cast?: string[];
  budget?: number;
  revenue?: number;
}

export interface MoviesListResponse {
  count: number;
  next: string | null;
  previous: string | null;
  results: Movie[];
}
