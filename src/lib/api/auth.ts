import { apiClient, setTokens, clearTokens } from './client';
import type { Token, SignupRequest, LoginRequest, User } from './types';

export const authApi = {
  async signup(data: SignupRequest): Promise<Token> {
    const response = await apiClient<Token>('/api/auth/signup', {
      method: 'POST',
      body: JSON.stringify(data),
      requireAuth: false,
    });
    setTokens(response.access_token, response.refresh_token);
    return response;
  },

  async login(data: LoginRequest): Promise<Token> {
    const response = await apiClient<Token>('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify(data),
      requireAuth: false,
    });
    setTokens(response.access_token, response.refresh_token);
    return response;
  },

  async getMe(): Promise<User> {
    return apiClient<User>('/api/auth/me');
  },

  logout(): void {
    clearTokens();
  },
};
