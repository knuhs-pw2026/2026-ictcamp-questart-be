from fastapi import FastAPI

from app.routers.users import router as user_router
from app.routers.stories import router as story_router

app = FastAPI(
    title="Questart API",
    version="1.0.0",
    description="""
Questart Backend API

사용자, 스토리, 퀘스트, 월드, 보상 데이터를 관리하는 API입니다.

This API is designed for:

- Questart Web App
- Questart Mobile App
- Microsoft Copilot Studio
- Internal AI Services
"""
)

app.include_router(user_router)
app.include_router(story_router)
