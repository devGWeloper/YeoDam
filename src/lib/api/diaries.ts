import { apiClient } from './client';
import type { Diary, DiaryCreate, DiaryWithAIResponse, DiaryChoiceUpdate } from './types';

export const diariesApi = {
  async create(data: DiaryCreate): Promise<DiaryWithAIResponse> {
    return apiClient<DiaryWithAIResponse>('/api/diaries', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  },

  async getAll(skip = 0, limit = 20): Promise<Diary[]> {
    return apiClient<Diary[]>(`/api/diaries?skip=${skip}&limit=${limit}`);
  },

  async getById(id: string): Promise<Diary> {
    return apiClient<Diary>(`/api/diaries/${id}`);
  },

  async delete(id: string): Promise<void> {
    return apiClient<void>(`/api/diaries/${id}`, {
      method: 'DELETE',
    });
  },

  async updateChoice(id: string, data: DiaryChoiceUpdate): Promise<Diary> {
    return apiClient<Diary>(`/api/diaries/${id}/choice`, {
      method: 'PATCH',
      body: JSON.stringify(data),
    });
  },
};
