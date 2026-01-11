export const API_ENDPOINTS = {
  auth: {
    login: '/api/auth/login/',
    logout: '/api/auth/logout/',
    user: '/api/auth/user/',
    refresh: '/api/auth/refresh/',
  },
  movies: {
    list: (page: number) => `/api/movies/?page=${page}`,
    detail: (slug: string) => `/api/movies/${slug}/`,
    importByDirector: '/api/movies/import-by-director/',
    like: (slug: string) => `/api/movies/${slug}/like/`,
    unlike: (slug: string) => `/api/movies/${slug}/unlike/`,
    reviews: (slug: string) => `/api/movies/${slug}/reviews/`,
  },
} as const;
