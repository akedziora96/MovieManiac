import { withAuth } from 'next-auth/middleware';

export default withAuth({
  pages: {
    signIn: '/login',
  },
  callbacks: {
    authorized({ token }) {
      // Allow access only if token exists and has no error
      return !!token && !token.error;
    },
  },
});

export const config = {
  matcher: ['/', '/movies/:path*'],
};
