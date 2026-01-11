import CredentialsProvider from 'next-auth/providers/credentials';
import type { NextAuthOptions, User } from 'next-auth';
import { login } from '@/lib/services/authService';
import type { LoginCredentials } from '@/types/auth';
import { API_BASE_URL } from '@/lib/config';
import { API_ENDPOINTS } from '@/lib/api-endpoints';

async function refreshAccessToken(token: any) {
  try {
    const response = await fetch(`${API_BASE_URL}${API_ENDPOINTS.auth.refresh}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ refresh: token.refreshToken }),
    });

    if (!response.ok) {
      throw new Error('Token refresh failed');
    }

    const refreshedTokens = await response.json();

    return {
      ...token,
      accessToken: refreshedTokens.access,
      refreshToken: refreshedTokens.refresh ?? token.refreshToken,
      accessTokenExpires: Date.now() + 60 * 60 * 1000, // 60 minutes
    };
  } catch (error) {
    return {
      ...token,
      error: 'RefreshAccessTokenError',
    };
  }
}

export const authOptions: NextAuthOptions = {
  providers: [
    CredentialsProvider({
      name: 'DRF Backend',
      credentials: {
        email: { label: 'Email', type: 'text' },
        password: { label: 'Hasło', type: 'password' },
      },
      async authorize(credentials: LoginCredentials | undefined): Promise<User | null> {
        if (!credentials?.email || !credentials.password) return null;

        try {
          // Get JWT tokens + user data from Django (single request)
          const response = await login(credentials);

          return {
            id: String(response.user.pk),
            email: response.user.email,
            first_name: response.user.first_name,
            last_name: response.user.last_name,
            accessToken: response.access,
            refreshToken: response.refresh,
            accessTokenExpires: Date.now() + 60 * 60 * 1000, // 60 minutes
          } as User;
        } catch {
          return null;
        }
      },
    }),
  ],
  session: {
    strategy: 'jwt',
    maxAge: 7 * 24 * 60 * 60,
  },
  pages: { signIn: '/login' },
  secret: process.env.NEXTAUTH_SECRET || 'development-secret-please-change-in-production',
  callbacks: {
    async jwt({ token, user }) {
      // Initial sign in
      if (user) {
        token.id = user.id;
        token.email = user.email;
        token.name = `${user.first_name} ${user.last_name}`.trim() || user.email;
        token.accessToken = user.accessToken;
        token.refreshToken = user.refreshToken;
        token.accessTokenExpires = user.accessTokenExpires;
        return token;
      }

      // Return previous token if the access token has not expired yet
      if (Date.now() < (token.accessTokenExpires as number)) {
        return token;
      }

      // Access token has expired, try to refresh it
      return refreshAccessToken(token);
    },
    async session({ session, token }) {
      session.user = {
        id: token.id as string,
        email: token.email as string,
        name: token.name as string,
      };
      session.accessToken = token.accessToken as string;
      session.refreshToken = token.refreshToken as string;
      session.error = token.error as string | undefined;
      return session;
    },
  },
};