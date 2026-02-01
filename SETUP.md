# YeoDam 설정 가이드

이 문서는 YeoDam 프로젝트를 처음 설정하고 실행하는 방법을 단계별로 안내합니다.

## 1. 필수 준비물

- **Node.js 18+** (Frontend)
- **Python 3.11+** (Backend)
- **PostgreSQL** 데이터베이스
- **Groq API 키**

## 2. 프로젝트 클론

```bash
git clone https://github.com/your-username/yeodam.git
cd yeodam
```

## 3. Groq API 키 발급

1. [Groq Console](https://console.groq.com/)에 접속
2. 회원가입 (Google 계정으로 가능)
3. 왼쪽 메뉴에서 **API Keys** 클릭
4. **Create API Key** 버튼 클릭
5. 키 이름 입력 (예: "yeodam-dev")
6. 생성된 키를 복사 (한 번만 표시됨!)

## 4. 데이터베이스 설정

### macOS (Homebrew)

```bash
# PostgreSQL 설치
brew install postgresql@14

# PostgreSQL 시작
brew services start postgresql@14

# 데이터베이스 생성
createdb yeodam
```

### Ubuntu/Debian

```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo -u postgres createdb yeodam
```

### Windows

1. [PostgreSQL 설치 파일](https://www.postgresql.org/download/windows/) 다운로드
2. 설치 진행
3. pgAdmin을 열어 "yeodam" 데이터베이스 생성

## 5. Backend 설정 (FastAPI)

```bash
cd backend

# 가상환경 생성
python -m venv venv

# 가상환경 활성화
source venv/bin/activate  # macOS/Linux
# .\venv\Scripts\activate  # Windows

# 의존성 설치
pip install -r requirements.txt

# 환경 변수 설정
cp .env.example .env
```

### backend/.env 파일 수정

```bash
# 데이터베이스 URL
DATABASE_URL=postgresql://postgres:password@localhost:5432/yeodam

# Groq API 키 (위에서 발급받은 키)
GROQ_API_KEY=gsk_여기에_API_키_붙여넣기

# JWT 설정 (다음 명령어로 생성: openssl rand -hex 32)
JWT_SECRET_KEY=여기에_생성된_시크릿_붙여넣기
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# CORS 설정
CORS_ORIGINS=http://localhost:3000
```

### JWT Secret 생성 방법

```bash
openssl rand -hex 32
```

### 데이터베이스 마이그레이션

```bash
# backend 폴더에서 실행
alembic upgrade head
```

### Backend 서버 실행

```bash
# backend 폴더에서 실행
uvicorn main:app --reload --port 8000
```

서버가 시작되면:
- API: http://localhost:8000
- Swagger 문서: http://localhost:8000/docs
- ReDoc 문서: http://localhost:8000/redoc

## 6. Frontend 설정 (Next.js)

새 터미널에서:

```bash
# 프로젝트 루트로 이동
cd /path/to/yeodam

# 의존성 설치
npm install

# 환경 변수 설정
cp .env.example .env.local
```

### .env.local 파일 확인

```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Frontend 서버 실행

```bash
npm run dev
```

브라우저에서 [http://localhost:3000](http://localhost:3000)을 열어 확인합니다.

## 7. 테스트 플로우

### 7.1 회원가입

1. http://localhost:3000 접속
2. "오늘 어땠어?" 버튼 클릭
3. 로그인 페이지에서 "회원가입" 링크 클릭
4. 이메일, 비밀번호 입력 후 가입

### 7.2 온보딩

1. 회원가입 후 자동으로 온보딩 페이지로 이동
2. "요즘 어떠세요?" 질문에 답변 선택
3. "여담에서 원하는 건?" 질문에 답변 선택
4. "시작하기" 버튼 클릭

### 7.3 일기 작성 테스트

1. 일기 작성 페이지에서 내용 입력
   예: "오늘 회사에서 발표했는데 너무 떨렸어"
2. "저장하기" 버튼 클릭
3. AI 응답 확인:
   - 💙 공감 메시지
   - 👀 패턴 관찰 (있는 경우)
   - 3개 버튼: "더 이야기하기", "조언 듣기", "그냥 넘기기"

### 7.4 AI 기능 테스트

**더 이야기하기:**
1. "더 이야기하기" 버튼 클릭
2. AI의 추가 질문이나 공감 메시지 확인

**조언 듣기:**
1. "조언 듣기" 버튼 클릭
2. AI의 조언 메시지 확인

## 8. API 테스트 (Swagger UI)

http://localhost:8000/docs 에서 직접 API를 테스트할 수 있습니다.

### 회원가입 테스트
1. POST `/api/auth/signup` 확장
2. "Try it out" 클릭
3. Request body 입력:
   ```json
   {
     "email": "test@example.com",
     "password": "password123"
   }
   ```
4. "Execute" 클릭
5. Response에서 `access_token` 확인

### 인증된 API 테스트
1. 상단의 "Authorize" 버튼 클릭
2. `access_token` 값 입력
3. 이후 모든 API에 자동으로 토큰 적용

## 9. 문제 해결

### 데이터베이스 연결 오류

```
Error: Connection refused
```

**해결방법:**
- PostgreSQL이 실행 중인지 확인: `brew services list`
- `DATABASE_URL`이 올바른지 확인
- 데이터베이스 이름이 존재하는지 확인

### Alembic 마이그레이션 오류

```
Error: Target database is not up to date
```

**해결방법:**
```bash
cd backend
alembic upgrade head
```

### Groq API 오류

```
Error: Invalid API key
```

**해결방법:**
- Groq Console에서 API 키 재확인
- `.env` 파일에서 `GROQ_API_KEY` 앞뒤 공백 제거
- 키가 `gsk_`로 시작하는지 확인

### CORS 오류

```
Access to fetch at 'http://localhost:8000' has been blocked by CORS policy
```

**해결방법:**
- backend/.env의 `CORS_ORIGINS`에 `http://localhost:3000` 포함 확인
- Backend 서버 재시작

### Frontend에서 API 연결 실패

```
Error: fetch failed
```

**해결방법:**
- Backend 서버가 실행 중인지 확인 (port 8000)
- `.env.local`의 `NEXT_PUBLIC_API_URL` 확인
- 브라우저 개발자 도구에서 Network 탭 확인

## 10. 유용한 명령어

### Backend

```bash
# 가상환경 활성화
source backend/venv/bin/activate

# 서버 실행
cd backend && uvicorn main:app --reload --port 8000

# 마이그레이션 생성
alembic revision --autogenerate -m "description"

# 마이그레이션 적용
alembic upgrade head

# 마이그레이션 롤백
alembic downgrade -1
```

### Frontend

```bash
# 개발 서버
npm run dev

# 프로덕션 빌드
npm run build

# 프로덕션 실행
npm run start

# 린트
npm run lint
```

## 11. 프로젝트 구조

```
yeodam/
├── backend/                 # FastAPI 백엔드
│   ├── main.py             # 앱 엔트리포인트
│   ├── requirements.txt    # Python 의존성
│   ├── alembic/            # DB 마이그레이션
│   └── app/
│       ├── config.py       # 환경 설정
│       ├── database.py     # DB 연결
│       ├── models/         # SQLAlchemy 모델
│       ├── schemas/        # Pydantic 스키마
│       ├── routers/        # API 라우터
│       ├── services/       # 비즈니스 로직
│       ├── core/           # 보안, 의존성
│       └── ai/             # AI 통합
│
├── src/                    # Next.js 프론트엔드
│   ├── app/               # App Router 페이지
│   ├── components/        # React 컴포넌트
│   └── lib/
│       ├── api/           # API 클라이언트
│       └── auth-context.tsx # 인증 컨텍스트
│
└── .env.example           # 환경 변수 예시
```

## 지원

문제가 발생하면 다음을 확인하세요:
- 모든 환경 변수가 올바르게 설정되었는지
- PostgreSQL이 실행 중인지
- Python 3.11+, Node.js 18+ 버전인지
- 가상환경이 활성화되어 있는지

추가 질문은 GitHub Issues에 남겨주세요.
