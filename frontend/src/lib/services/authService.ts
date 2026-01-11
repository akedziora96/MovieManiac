import { API_BASE_URL } from '../config';
import { API_ENDPOINTS } from '../api-endpoints';
import type { LoginCredentials, LoginResponse } from '@/types/auth';

export async function login(credentials: LoginCredentials): Promise<LoginResponse> {
  const res = await fetch(`${API_BASE_URL}${API_ENDPOINTS.auth.login}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(credentials),
  });

  if (!res.ok) {
    const error = await res.json().catch(() => ({ detail: 'Login failed' }));
    throw new Error(error.detail || 'Login failed');
  }

  return res.json();
}

