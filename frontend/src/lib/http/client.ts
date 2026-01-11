import { getSession, signOut } from 'next-auth/react';
import { API_BASE_URL } from '../config';
import { HttpClient } from './core';

export const clientHttpClient = new HttpClient({
  baseUrl: API_BASE_URL,
  getHeaders: async (): Promise<Record<string, string>> => {
    const session = await getSession();
    const accessToken = session?.accessToken;
    return accessToken ? { Authorization: `Bearer ${accessToken}` } : {};
  },
  onUnauthorized: () => {
    signOut({ callbackUrl: '/login' });
  },
});