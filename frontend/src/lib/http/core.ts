export class HttpError extends Error {
  constructor(
    public status: number,
    public statusText: string,
    message?: string
  ) {
    super(message || `HTTP ${status}: ${statusText}`);
    this.name = 'HttpError';
  }
}

export class UnauthorizedError extends HttpError {
  constructor() {
    super(401, 'Unauthorized', 'Sesja wygasła. Zaloguj się ponownie.');
    this.name = 'UnauthorizedError';
  }
}

export class ConnectionError extends Error {
  constructor(message?: string) {
    super(message || 'Nie można połączyć się z serwerem. Sprawdź czy backend działa.');
    this.name = 'ConnectionError';
  }
}

export type RequestOptions = {
  cache?: RequestCache;
  revalidate?: number;
  tags?: string[];
};

type HttpClientConfig = {
  baseUrl: string;
  getHeaders?: () => Promise<Record<string, string>> | Record<string, string>;
  credentials?: RequestCredentials;
  onUnauthorized?: () => void;
};

export class HttpClient {
  constructor(private config: HttpClientConfig) {}

  private async request<T>(
    method: string,
    path: string,
    body?: unknown,
    options?: RequestOptions
  ): Promise<T> {
    const nextConfig: { revalidate?: number; tags?: string[] } = {};
    if (options?.revalidate !== undefined) nextConfig.revalidate = options.revalidate;
    if (options?.tags) nextConfig.tags = options.tags;

    const customHeaders = this.config.getHeaders ? await this.config.getHeaders() : {};

    try {
      const res = await fetch(`${this.config.baseUrl}${path}`, {
        method,
        headers: {
          'Content-Type': 'application/json',
          ...customHeaders,
        },
        credentials: this.config.credentials,
        body: body ? JSON.stringify(body) : undefined,
        cache: options?.cache,
        ...(Object.keys(nextConfig).length > 0 && { next: nextConfig }),
      });

      if (!res.ok) {
        if (res.status === 401) {
          this.config.onUnauthorized?.();
          throw new UnauthorizedError();
        }
        throw new HttpError(res.status, res.statusText);
      }

      if (res.status === 204 || res.headers.get('content-length') === '0') {
        return undefined as T;
      }

      return res.json();
    } catch (error) {
      // Check if it's already an HttpError (thrown by us)
      if (error instanceof HttpError) {
        throw error;
      }

      // Handle fetch/network errors (ECONNREFUSED, etc.)
      if (error instanceof Error) {
        // Check for connection refused or other network errors
        if ('cause' in error && error.cause) {
          const cause = error.cause as any;
          if (cause.code === 'ECONNREFUSED' || cause.errno === 'ECONNREFUSED') {
            throw new ConnectionError();
          }
        }
        // Generic network error
        throw new ConnectionError(error.message);
      }

      // Unknown error type
      throw new ConnectionError();
    }
  }

  get<T>(path: string, options?: RequestOptions) {
    return this.request<T>('GET', path, undefined, options);
  }

  post<T, B = unknown>(path: string, body?: B, options?: RequestOptions) {
    return this.request<T>('POST', path, body, options);
  }

  put<T, B = unknown>(path: string, body?: B, options?: RequestOptions) {
    return this.request<T>('PUT', path, body, options);
  }

  delete<T>(path: string, options?: RequestOptions) {
    return this.request<T>('DELETE', path, undefined, options);
  }
}
