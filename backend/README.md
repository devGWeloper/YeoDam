# YeoDam Backend (FastAPI)

AI 기반 한 줄 일기 서비스의 백엔드 API

## 기술 스택

- **FastAPI** - 고성능 Python 웹 프레임워크
- **SQLAlchemy** - ORM
- **PostgreSQL** - 데이터베이스
- **Alembic** - DB 마이그레이션
- **Groq** - AI API

## 설치 및 실행

### 1. 가상환경 생성 및 활성화

```bash
cd backend
python -m venv venv
source venv/bin/activate  # macOS/Linux
# 또는
.\venv\Scripts\activate  # Windows
```

### 2. 의존성 설치

```bash
pip install -r requirements.txt
```

### 3. 환경 변수 설정

```bash
cp .env.example .env
# .env 파일 편집하여 실제 값 입력
```

### 4. 데이터베이스 마이그레이션

```bash
alembic upgrade head
```

### 5. 서버 실행

```bash
uvicorn main:app --reload --port 8000
```

## API 문서

서버 실행 후 다음 URL에서 확인:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 프로젝트 구조

```
backend/
├── main.py                 # FastAPI 앱 엔트리포인트
├── requirements.txt        # Python 의존성
├── alembic/               # DB 마이그레이션
├── app/
│   ├── config.py          # 환경 변수 설정
│   ├── database.py        # DB 연결
│   ├── models/            # SQLAlchemy 모델
│   ├── schemas/           # Pydantic 스키마
│   ├── routers/           # API 라우터
│   ├── services/          # 비즈니스 로직
│   ├── core/              # 보안, 의존성
│   └── ai/                # AI 통합
```

## API 엔드포인트

### 인증 (`/api/auth`)
- `POST /signup` - 회원가입
- `POST /login` - 로그인
- `POST /refresh` - 토큰 갱신
- `GET /me` - 현재 사용자 정보

### 사용자 (`/api/users`)
- `GET /me` - 내 정보 조회
- `PATCH /me` - 내 정보 수정
- `POST /onboarding` - 온보딩 완료

### 일기 (`/api/diaries`)
- `POST /` - 일기 작성 + AI 응답
- `GET /` - 일기 목록
- `GET /{id}` - 일기 상세
- `DELETE /{id}` - 일기 삭제
- `PATCH /{id}/choice` - 사용자 선택 저장

### AI (`/api/ai`)
- `POST /advice` - 조언 요청
- `POST /continue` - 더 이야기하기

### 메모리 (`/api/memories`)
- `GET /` - 메모리 목록
- `PATCH /{id}` - 메모리 수정
- `DELETE /{id}` - 메모리 삭제
- `PATCH /{id}/toggle` - 활성화/비활성화
