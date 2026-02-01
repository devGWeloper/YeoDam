'use client'

import { useState } from 'react'
import { aiApi } from '@/lib/api'

interface AIResponseProps {
  diaryId: string
  empathy: string
  observation?: string | null
  advice?: string | null
  onContinue?: () => void
  onAdvice?: () => void
  onSkip?: () => void
}

export default function AIResponse({
  diaryId,
  empathy,
  observation,
  advice,
  onContinue,
  onAdvice,
  onSkip,
}: AIResponseProps) {
  const [isLoadingMore, setIsLoadingMore] = useState(false)
  const [isLoadingAdvice, setIsLoadingAdvice] = useState(false)
  const [continueMessage, setContinueMessage] = useState<string | null>(null)
  const [adviceMessage, setAdviceMessage] = useState<string | null>(advice || null)

  const handleContinue = async () => {
    setIsLoadingMore(true)
    try {
      const data = await aiApi.continueConversation(diaryId)
      setContinueMessage(data.message)
      onContinue?.()
    } catch (error) {
      console.error('Failed to continue conversation:', error)
    } finally {
      setIsLoadingMore(false)
    }
  }

  const handleAdvice = async () => {
    setIsLoadingAdvice(true)
    try {
      const data = await aiApi.getAdvice(diaryId)
      setAdviceMessage(data.advice)
      onAdvice?.()
    } catch (error) {
      console.error('Failed to get advice:', error)
    } finally {
      setIsLoadingAdvice(false)
    }
  }

  const handleSkip = () => {
    onSkip?.()
  }

  return (
    <div className="space-y-6">
      {/* 공감 메시지 */}
      <div className="bg-gradient-to-br from-blue-50 to-indigo-50 rounded-lg p-6 border border-blue-100">
        <div className="flex items-start space-x-3">
          <div className="flex-shrink-0">
            <div className="w-10 h-10 bg-blue-500 rounded-full flex items-center justify-center">
              <span className="text-white text-lg">💙</span>
            </div>
          </div>
          <div className="flex-1">
            <h3 className="text-sm font-medium text-blue-900 mb-2">여담이</h3>
            <p className="text-blue-800 leading-relaxed">{empathy}</p>
          </div>
        </div>
      </div>

      {/* 관찰 메시지 */}
      {observation && (
        <div className="bg-gradient-to-br from-purple-50 to-pink-50 rounded-lg p-6 border border-purple-100">
          <div className="flex items-start space-x-3">
            <div className="flex-shrink-0">
              <div className="w-10 h-10 bg-purple-500 rounded-full flex items-center justify-center">
                <span className="text-white text-lg">👀</span>
              </div>
            </div>
            <div className="flex-1">
              <h3 className="text-sm font-medium text-purple-900 mb-2">패턴 관찰</h3>
              <p className="text-purple-800 leading-relaxed">{observation}</p>
            </div>
          </div>
        </div>
      )}

      {/* 더 이야기하기 메시지 */}
      {continueMessage && (
        <div className="bg-gradient-to-br from-green-50 to-teal-50 rounded-lg p-6 border border-green-100">
          <div className="flex items-start space-x-3">
            <div className="flex-shrink-0">
              <div className="w-10 h-10 bg-green-500 rounded-full flex items-center justify-center">
                <span className="text-white text-lg">💬</span>
              </div>
            </div>
            <div className="flex-1">
              <h3 className="text-sm font-medium text-green-900 mb-2">여담이</h3>
              <p className="text-green-800 leading-relaxed">{continueMessage}</p>
            </div>
          </div>
        </div>
      )}

      {/* 조언 메시지 */}
      {adviceMessage && (
        <div className="bg-gradient-to-br from-amber-50 to-orange-50 rounded-lg p-6 border border-amber-100">
          <div className="flex items-start space-x-3">
            <div className="flex-shrink-0">
              <div className="w-10 h-10 bg-amber-500 rounded-full flex items-center justify-center">
                <span className="text-white text-lg">💡</span>
              </div>
            </div>
            <div className="flex-1">
              <h3 className="text-sm font-medium text-amber-900 mb-2">조언</h3>
              <p className="text-amber-800 leading-relaxed">{adviceMessage}</p>
            </div>
          </div>
        </div>
      )}

      {/* 선택 버튼 */}
      {!continueMessage && !adviceMessage && (
        <div className="space-y-3">
          <button
            onClick={handleContinue}
            disabled={isLoadingMore}
            className="w-full py-3 px-4 bg-blue-500 text-white rounded-lg hover:bg-blue-600 disabled:bg-blue-300 transition-colors font-medium"
          >
            {isLoadingMore ? '생각 중...' : '더 이야기하기'}
          </button>
          <button
            onClick={handleAdvice}
            disabled={isLoadingAdvice}
            className="w-full py-3 px-4 bg-purple-500 text-white rounded-lg hover:bg-purple-600 disabled:bg-purple-300 transition-colors font-medium"
          >
            {isLoadingAdvice ? '조언 준비 중...' : '조언 듣기'}
          </button>
          <button
            onClick={handleSkip}
            className="w-full py-3 px-4 bg-gray-200 text-gray-700 rounded-lg hover:bg-gray-300 transition-colors font-medium"
          >
            그냥 넘기기
          </button>
        </div>
      )}

      {/* 완료 후 홈으로 버튼 */}
      {(continueMessage || adviceMessage) && (
        <button
          onClick={() => window.location.href = '/'}
          className="w-full py-3 px-4 bg-slate-700 text-white rounded-lg hover:bg-slate-800 transition-colors font-medium"
        >
          홈으로 돌아가기
        </button>
      )}
    </div>
  )
}
