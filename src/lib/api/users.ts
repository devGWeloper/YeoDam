import { apiClient } from './client';
import type { User, UserUpdate, OnboardingRequest } from './types';

export const usersApi = {
  async getMe(): Promise<User> {
    return apiClient<User>('/api/users/me');
  },

  async updateMe(data: UserUpdate): Promise<User> {
    return apiClient<User>('/api/users/me', {
      method: 'PATCH',
      body: JSON.stringify(data),
    });
  },

  async completeOnboarding(data: OnboardingRequest): Promise<User> {
    return apiClient<User>('/api/users/onboarding', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  },
};
