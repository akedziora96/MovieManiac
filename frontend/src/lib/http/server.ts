import { getServerSession } from 'next-auth';
import { authOptions } from '../auth';
import { API_BASE_URL } from '../config';
import { HttpClient } from './core';

export const serverHttpClient = new HttpClient({
  baseUrl: API_BASE_URL,
  getHeaders: async (): Promise<Record<string, string>> => {
    const session = await getServerSession(authOptions);
    const accessToken = session?.accessToken;
    return accessToken ? { Authorization: `Bearer ${accessToken}` } : {};
  },
});
