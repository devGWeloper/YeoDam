'use client'

import { useAuth } from '@/lib/auth-context'
import { useRouter } from 'next/navigation'

export default function Home() {
  const { user, isAuthenticated, isLoading, logout } = useAuth()
  const router = useRouter()

  const handleStart = () => {
    if (isAuthenticated) {
      router.push('/diary/new')
    } else {
      router.push('/signin')
    }
  }

  if (isLoading) {
    return (
      <main className="min-h-screen flex items-center justify-center bg-gradient-to-b from-slate-50 to-slate-100">
        <div className="text-slate-500">로딩 중...</div>
      </main>
    )
  }

  return (
    <main className="min-h-screen flex items-center justify-center bg-gradient-to-b from-slate-50 to-slate-100">
      <div className="text-center space-y-8 p-8">
        <h1 className="text-4xl font-bold text-slate-800">여담</h1>
        <p className="text-lg text-slate-600">오늘 하루, 어떠셨어요?</p>

        <button
          onClick={handleStart}
          className="px-8 py-4 bg-blue-500 hover:bg-blue-600 text-white rounded-lg text-lg font-medium transition-colors"
        >
          오늘 어땠어?
        </button>

        {isAuthenticated && user && (
          <div className="mt-8 space-y-4">
            <p className="text-sm text-slate-500">
              {user.nickname || user.email}님, 안녕하세요!
            </p>
            <button
              onClick={logout}
              className="text-sm text-slate-500 hover:text-slate-700"
            >
              로그아웃
            </button>
          </div>
        )}
      </div>
    </main>
  )
}
