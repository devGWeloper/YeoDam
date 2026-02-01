# YeoDam (여담) - AI 기반 한 줄 일기 서비스

"힘든 날, 사용자가 이 앱을 먼저 열고 한 줄을 쓰는가?"

사용자를 분석/진단하지 않고, 따뜻하게 공감하며 기억하는 디지털 동반자입니다.

## 기술 스택

### Frontend
- **Next.js 14** (App Router)
- **React**, **TypeScript**
- **Tailwind CSS**

### Backend
- **FastAPI** (Python)
- **SQLAlchemy** (ORM)
- **Pydantic** (데이터 검증)
- **JWT** 인증 (python-jose)
- **Groq API** (AI)

### Database
- **PostgreSQL**

## 시스템 아키텍처

```
Frontend (Next.js)              Backend (FastAPI)
├─ React + Tailwind CSS         ├─ Python FastAPI
├─ 정적 페이지 렌더링            ├─ REST API 엔드포인트
└─ API 호출 (fetch)             ├─ SQLAlchemy ORM
         ↓                      ├─ JWT 인증
    HTTP 요청                   └─ Groq AI 통합
         ↓                           ↓
                   PostgreSQL
                   ├─ User
                   ├─ Diary
                   └─ Memory
```

## 시작하기

### 1. 저장소 클론

```bash
git clone https://github.com/your-username/yeodam.git
cd yeodam
```

### 2. Backend 설정

```bash
cd backend

# 가상환경 생성 및 활성화
python -m venv venv
source venv/bin/activate  # macOS/Linux
# .\venv\Scripts\activate  # Windows

# 의존성 설치
pip install -r requirements.txt

# 환경 변수 설정
cp .env.example .env
# .env 파일 편집하여 실제 값 입력
```

### 3. 데이터베이스 설정

```bash
# PostgreSQL 설치 (macOS)
brew install postgresql@14
brew services start postgresql@14

# 데이터베이스 생성
createdb yeodam

# 마이그레이션 실행
alembic upgrade head
```

### 4. Frontend 설정

```bash
cd ..  # 프로젝트 루트로 이동

# 의존성 설치
npm install

# 환경 변수 설정
cp .env.example .env.local
# NEXT_PUBLIC_API_URL 확인
```

### 5. 개발 서버 실행

두 개의 터미널에서 각각 실행:

**Backend (터미널 1)**
```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload --port 8000
```

**Frontend (터미널 2)**
```bash
npm run dev
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API 문서 (Swagger): http://localhost:8000/docs

## 프로젝트 구조

```
yeodam/
├── src/                        # Frontend (Next.js)
│   ├── app/
│   │   ├── (auth)/
│   │   │   ├── signin/         # 로그인
│   │   │   ├── signup/         # 회원가입
│   │   │   └── onboarding/     # 온보딩
│   │   └── (main)/
│   │       └── diary/
│   │           ├── new/        # 일기 작성
│   │           └── [id]/       # 일기 상세
│   ├── components/
│   │   └── AIResponse.tsx      # AI 응답 컴포넌트
│   └── lib/
│       ├── api/                # API 클라이언트
│       └── auth-context.tsx    # 인증 컨텍스트
│
├── backend/                    # Backend (FastAPI)
│   ├── main.py                 # 앱 엔트리포인트
│   ├── app/
│   │   ├── config.py           # 환경 변수
│   │   ├── database.py         # DB 연결
│   │   ├── models/             # SQLAlchemy 모델
│   │   ├── schemas/            # Pydantic 스키마
│   │   ├── routers/            # API 라우터
│   │   ├── services/           # 비즈니스 로직
│   │   ├── core/               # 보안, 의존성
│   │   └── ai/                 # AI 통합
│   └── alembic/                # DB 마이그레이션
│
└── prisma/                     # (레거시 - 더 이상 사용하지 않음)
```

## API 엔드포인트

### 인증 (`/api/auth`)
| Method | Endpoint | 설명 |
|--------|----------|------|
| POST | `/signup` | 회원가입 |
| POST | `/login` | 로그인 (JWT 발급) |
| POST | `/refresh` | 토큰 갱신 |
| GET | `/me` | 현재 사용자 정보 |

### 사용자 (`/api/users`)
| Method | Endpoint | 설명 |
|--------|----------|------|
| GET | `/me` | 내 정보 조회 |
| PATCH | `/me` | 내 정보 수정 |
| POST | `/onboarding` | 온보딩 완료 |

### 일기 (`/api/diaries`)
| Method | Endpoint | 설명 |
|--------|----------|------|
| POST | `/` | 일기 작성 + AI 응답 |
| GET | `/` | 일기 목록 |
| GET | `/{id}` | 일기 상세 |
| DELETE | `/{id}` | 일기 삭제 |
| PATCH | `/{id}/choice` | 사용자 선택 저장 |

### AI (`/api/ai`)
| Method | Endpoint | 설명 |
|--------|----------|------|
| POST | `/advice` | 조언 요청 |
| POST | `/continue` | 더 이야기하기 |

### 메모리 (`/api/memories`)
| Method | Endpoint | 설명 |
|--------|----------|------|
| GET | `/` | 메모리 목록 |
| PATCH | `/{id}` | 메모리 수정 |
| DELETE | `/{id}` | 메모리 삭제 |
| PATCH | `/{id}/toggle` | 활성화/비활성화 |

## AI 응답 구조

YeoDam의 AI는 다음과 같은 3단 구조로 응답합니다:

1. **공감 (Empathy)**: 사용자의 감정을 따뜻하게 반영
2. **관찰 (Observation)**: 반복되는 패턴이 있을 경우에만 언급
3. **조언 (Advice)**: 사용자가 요청했을 때만 제공

```json
{
  "empathy": "오늘 꽤 지치고 버거운 하루였을 것 같아요.",
  "observation": "최근에 '피곤하다'는 표현이 자주 보여요.",
  "choices": ["더 이야기하기", "그냥 넘기기", "조언 듣기"]
}
```

## 데이터베이스 스키마

### User (사용자)
- 이메일, 비밀번호 (해시)
- 닉네임, 현재 상태
- 원하는 것 (기록, 위로, 공감, 조언)
- 온보딩 정보

### Diary (일기)
- 일기 내용
- AI 공감/관찰/조언
- 사용자 선택 추적

### Memory (메모리)
- 메모리 내용
- 카테고리 (preference, fact, emotion, stressor)
- 소스 (onboarding, diary, conversation)
- 활성화 상태

## 환경 변수

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Backend (backend/.env)
```
DATABASE_URL=postgresql://user:password@localhost:5432/yeodam
GROQ_API_KEY=gsk_xxx
JWT_SECRET_KEY=your-secret-key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
CORS_ORIGINS=http://localhost:3000
```

## 개발 가이드

### Alembic 마이그레이션

스키마 변경 시:

```bash
cd backend
source venv/bin/activate

# 새 마이그레이션 생성
alembic revision --autogenerate -m "description"

# 마이그레이션 적용
alembic upgrade head

# 롤백
alembic downgrade -1
```

### 테스트

```bash
# Backend 테스트
cd backend
pytest

# Frontend 빌드 테스트
npm run build
```

## 성공 지표

- **기술 지표**
  - AI 응답 시간 < 3초
  - 99% 가동률
  - 페이지 로드 < 1초

- **사용자 지표**
  - Day 2 리텐션 > 30%
  - 주간 활성 사용자당 평균 일기 수 > 3
  - 정성적 피드백: "힘든 날 먼저 여담을 열었다"

## 라이선스

MIT

## 기여

이슈 및 PR은 환영합니다!
