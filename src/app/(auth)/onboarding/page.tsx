'use client'

import { useState } from 'react'
import { useRouter } from 'next/navigation'
import { usersApi } from '@/lib/api'
import { useAuth } from '@/lib/auth-context'
import type { OnboardingRequest } from '@/lib/api/types'

const STATES = [
  { value: '괜찮음', label: '괜찮아요', emoji: '😊' },
  { value: '그냥', label: '그냥 그래요', emoji: '😐' },
  { value: '버거움', label: '좀 버거워요', emoji: '😓' },
] as const

const INTENTS = [
  { value: '기록', label: '기록하기', description: '하루를 간단히 남기고 싶어요' },
  { value: '위로', label: '위로받기', description: '힘든 날 편하게 털어놓고 싶어요' },
  { value: '공감', label: '공감받기', description: '내 감정을 알아주었으면 해요' },
  { value: '조언', label: '조언듣기', description: '가끔은 방향을 제시받고 싶어요' },
]

export default function Onboarding() {
  const router = useRouter()
  const { refreshUser } = useAuth()
  const [step, setStep] = useState(1)
  const [isSubmitting, setIsSubmitting] = useState(false)

  const [currentState, setCurrentState] = useState<'괜찮음' | '그냥' | '버거움' | null>(null)
  const [selectedIntents, setSelectedIntents] = useState<string[]>([])

  const toggleIntent = (intent: string) => {
    setSelectedIntents(prev =>
      prev.includes(intent)
        ? prev.filter(i => i !== intent)
        : [...prev, intent]
    )
  }

  const handleSubmit = async () => {
    if (!currentState || selectedIntents.length === 0) return

    setIsSubmitting(true)

    try {
      const data: OnboardingRequest = {
        current_state: currentState,
        user_intent: selectedIntents,
      }

      await usersApi.completeOnboarding(data)
      await refreshUser()
      router.push('/diary/new')
    } catch (error) {
      console.error('Onboarding failed:', error)
    } finally {
      setIsSubmitting(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-50 to-slate-100 py-12 px-4">
      <div className="max-w-md mx-auto">
        {/* Progress */}
        <div className="flex gap-2 mb-8">
          <div className={`flex-1 h-1 rounded ${step >= 1 ? 'bg-blue-500' : 'bg-slate-200'}`} />
          <div className={`flex-1 h-1 rounded ${step >= 2 ? 'bg-blue-500' : 'bg-slate-200'}`} />
        </div>

        {step === 1 && (
          <div className="space-y-8">
            <div className="text-center">
              <h1 className="text-2xl font-bold text-slate-800 mb-2">요즘 어떠세요?</h1>
              <p className="text-slate-600">솔직하게 선택해주세요</p>
            </div>

            <div className="space-y-3">
              {STATES.map((state) => (
                <button
                  key={state.value}
                  onClick={() => setCurrentState(state.value)}
                  className={`w-full p-4 rounded-lg border-2 text-left transition-all ${
                    currentState === state.value
                      ? 'border-blue-500 bg-blue-50'
                      : 'border-slate-200 hover:border-slate-300'
                  }`}
                >
                  <span className="text-2xl mr-3">{state.emoji}</span>
                  <span className="text-lg text-slate-800">{state.label}</span>
                </button>
              ))}
            </div>

            <button
              onClick={() => setStep(2)}
              disabled={!currentState}
              className="w-full px-6 py-3 bg-blue-500 hover:bg-blue-600 text-white rounded-lg font-medium transition-colors disabled:opacity-50"
            >
              다음
            </button>
          </div>
        )}

        {step === 2 && (
          <div className="space-y-8">
            <div className="text-center">
              <h1 className="text-2xl font-bold text-slate-800 mb-2">여담에서 원하는 건?</h1>
              <p className="text-slate-600">여러 개 선택해도 좋아요</p>
            </div>

            <div className="space-y-3">
              {INTENTS.map((intent) => (
                <button
                  key={intent.value}
                  onClick={() => toggleIntent(intent.value)}
                  className={`w-full p-4 rounded-lg border-2 text-left transition-all ${
                    selectedIntents.includes(intent.value)
                      ? 'border-blue-500 bg-blue-50'
                      : 'border-slate-200 hover:border-slate-300'
                  }`}
                >
                  <div className="font-medium text-slate-800">{intent.label}</div>
                  <div className="text-sm text-slate-500 mt-1">{intent.description}</div>
                </button>
              ))}
            </div>

            <div className="flex gap-3">
              <button
                onClick={() => setStep(1)}
                className="flex-1 px-6 py-3 border border-slate-300 hover:bg-slate-50 text-slate-700 rounded-lg font-medium transition-colors"
              >
                이전
              </button>
              <button
                onClick={handleSubmit}
                disabled={selectedIntents.length === 0 || isSubmitting}
                className="flex-1 px-6 py-3 bg-blue-500 hover:bg-blue-600 text-white rounded-lg font-medium transition-colors disabled:opacity-50"
              >
                {isSubmitting ? '저장 중...' : '시작하기'}
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
