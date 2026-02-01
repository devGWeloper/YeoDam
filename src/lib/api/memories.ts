import { apiClient } from './client';
import type { Memory, MemoryUpdate } from './types';

export const memoriesApi = {
  async getAll(activeOnly = true, skip = 0, limit = 50): Promise<Memory[]> {
    return apiClient<Memory[]>(
      `/api/memories?active_only=${activeOnly}&skip=${skip}&limit=${limit}`
    );
  },

  async getById(id: string): Promise<Memory> {
    return apiClient<Memory>(`/api/memories/${id}`);
  },

  async update(id: string, data: MemoryUpdate): Promise<Memory> {
    return apiClient<Memory>(`/api/memories/${id}`, {
      method: 'PATCH',
      body: JSON.stringify(data),
    });
  },

  async delete(id: string): Promise<void> {
    return apiClient<void>(`/api/memories/${id}`, {
      method: 'DELETE',
    });
  },

  async toggle(id: string): Promise<Memory> {
    return apiClient<Memory>(`/api/memories/${id}/toggle`, {
      method: 'PATCH',
    });
  },
};
