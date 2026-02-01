// Auth Types
export interface Token {
  access_token: string;
  refresh_token: string;
  token_type: string;
}

export interface SignupRequest {
  email: string;
  password: string;
  nickname?: string;
}

export interface LoginRequest {
  email: string;
  password: string;
}

// User Types
export interface User {
  id: string;
  email: string;
  nickname: string | null;
  current_state: string | null;
  user_intent: string[];
  advice_enabled: boolean;
  created_at: string;
  updated_at: string | null;
}

export interface UserUpdate {
  nickname?: string;
  current_state?: string;
  user_intent?: string[];
  advice_enabled?: boolean;
}

export interface OnboardingRequest {
  nickname?: string;
  current_state: '괜찮음' | '그냥' | '버거움';
  user_intent: string[];
  onboarding_info?: Record<string, unknown>;
}

// Diary Types
export interface Diary {
  id: string;
  user_id: string;
  content: string;
  entry_date: string;
  ai_empathy: string | null;
  ai_observation: string | null;
  ai_advice: string | null;
  user_choice: string | null;
  created_at: string;
  updated_at: string | null;
}

export interface DiaryCreate {
  content: string;
}

export interface AIResponse {
  empathy: string;
  observation: string;
  choices: string[];
}

export interface DiaryWithAIResponse {
  diary: Diary;
  ai_response: AIResponse;
}

export interface DiaryChoiceUpdate {
  choice: 'continue' | 'advice' | 'skip';
}

// Memory Types
export interface Memory {
  id: string;
  user_id: string;
  content: string;
  category: string | null;
  source: string | null;
  is_active: boolean;
  last_referenced_at: string;
  created_at: string;
  updated_at: string | null;
}

export interface MemoryUpdate {
  content?: string;
  category?: string;
  is_active?: boolean;
}

// AI Types
export interface AdviceResponse {
  advice: string;
}

export interface ContinueResponse {
  message: string;
}
