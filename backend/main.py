from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers import (
    auth_router,
    users_router,
    diaries_router,
    memories_router,
    ai_router,
)

app = FastAPI(
    title="YeoDam API",
    description="AI 기반 한 줄 일기 서비스 - 당신의 디지털 동반자",
    version="1.0.0",
)

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 등록
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(diaries_router)
app.include_router(memories_router)
app.include_router(ai_router)


@app.get("/")
def root():
    return {"message": "여담 API에 오신 것을 환영합니다", "docs": "/docs"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
