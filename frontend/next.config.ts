import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  env: {                                                                                                                                                
    NEXTAUTH_URL: process.env.NEXTAUTH_URL || 'http://localhost:3000',                                                                                  
    NEXTAUTH_SECRET: process.env.NEXTAUTH_SECRET || 'development-secret-please-change-in-production',                                                   
  },  
  async rewrites() {
    return [
      {
        source: '/api/:path((?!next-auth).*)*',
        destination: `${process.env.API_BASE_URL || 'http://localhost:8000'}/api/:path*`,
      },
    ];
  },
  images: {
    remotePatterns: [
      {
        protocol: 'https',
        hostname: 'm.media-amazon.com',
      },
      {
        protocol: 'https',
        hostname: 'image.tmdb.org',
      },
    ],
  },
};

export default nextConfig;
