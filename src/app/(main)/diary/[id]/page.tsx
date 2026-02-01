'use client'

import { useEffect, useState } from 'react'
import { useRouter, useParams } from 'next/navigation'
import { useAuth } from '@/lib/auth-context'
import { diariesApi } from '@/lib/api'
import AIResponse from '@/components/AIResponse'
import type { Diary } from '@/lib/api/types'

export default function DiaryDetail() {
  const router = useRouter()
  const params = useParams()
  const { isAuthenticated, isLoading: authLoading } = useAuth()
  const [diary, setDiary] = useState<Diary | null>(null)
  const [isLoading, setIsLoading] = useState(true)

  useEffect(() => {
    if (authLoading) return

    if (!isAuthenticated) {
      router.push('/signin')
      return
    }

    const fetchDiary = async () => {
      try {
        const data = await diariesApi.getById(params.id as string)
        setDiary(data)
      } catch (error) {
        console.error('Failed to fetch diary:', error)
      } finally {
        setIsLoading(false)
      }
    }

    fetchDiary()
  }, [isAuthenticated, authLoading, params.id, router])

  if (isLoading || authLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-b from-slate-50 to-slate-100">
        <div className="text-slate-600">로딩 중...</div>
      </div>
    )
  }

  if (!diary) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-b from-slate-50 to-slate-100">
        <div className="text-slate-600">일기를 찾을 수 없습니다</div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-50 to-slate-100">
      <div className="max-w-2xl mx-auto px-4 py-8">
        <button
          onClick={() => router.push('/')}
          className="text-slate-600 hover:text-slate-800 mb-8"
        >
          ← 홈으로
        </button>

        <div className="bg-white rounded-lg shadow-lg p-6 space-y-6">
          <div>
            <p className="text-sm text-slate-500 mb-2">
              {new Date(diary.entry_date).toLocaleDateString('ko-KR', {
                year: 'numeric',
                month: 'long',
                day: 'numeric',
              })}
            </p>
            <p className="text-lg text-slate-800">{diary.content}</p>
          </div>

          {diary.ai_empathy ? (
            <div className="border-t pt-6">
              <AIResponse
                diaryId={diary.id}
                empathy={diary.ai_empathy}
                observation={diary.ai_observation}
                advice={diary.ai_advice}
                onContinue={() => console.log('Continue conversation')}
                onAdvice={() => console.log('Get advice')}
                onSkip={() => router.push('/')}
              />
            </div>
          ) : (
            <div className="border-t pt-6">
              <p className="text-sm text-slate-500 text-center">
                AI 응답을 생성하고 있습니다...
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
