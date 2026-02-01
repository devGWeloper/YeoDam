import { apiClient } from './client';
import type { AdviceResponse, ContinueResponse } from './types';

export const aiApi = {
  async getAdvice(diaryId: string): Promise<AdviceResponse> {
    return apiClient<AdviceResponse>('/api/ai/advice', {
      method: 'POST',
      body: JSON.stringify({ diary_id: diaryId }),
    });
  },

  async continueConversation(diaryId: string): Promise<ContinueResponse> {
    return apiClient<ContinueResponse>('/api/ai/continue', {
      method: 'POST',
      body: JSON.stringify({ diary_id: diaryId }),
    });
  },
};
