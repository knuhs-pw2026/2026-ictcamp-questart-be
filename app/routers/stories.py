import uuid
from datetime import datetime

from fastapi import APIRouter

from app.schemas.story import (
    CreateStoryRequest,
    CreateStoryResponse,
)

router = APIRouter(
    prefix="/stories",
    tags=["Stories"]
)


@router.post(
    "",
    operation_id="createStory",
    summary="스토리 생성",
    description="""
Create a new story.

Use when:
- 사용자가 새로운 모험을 시작함
- AI가 새로운 세계를 생성함
- 기존 저장 데이터가 없음

Do not use when:
- 기존 스토리를 수정할 때
"""
)
def create_story(
    request: CreateStoryRequest
):
    return CreateStoryResponse(
        success=True,
        story_id=f"story_{uuid.uuid4().hex[:8]}"
    )


@router.get(
    "/{story_id}",
    operation_id="getStory",
    summary="스토리 조회",
    description="""
스토리 정보를 조회합니다.

Use when:
- 이어하기
- 세계 정보 로딩
- AI가 현재 세계 상태를 확인해야 할 때
"""
)
def get_story(
    story_id: str
):
    return {
        "story_id": story_id,
        "user_id": "user_123",
        "title": "햇살마을의 시작",
        "world_name": "햇살마을",
        "summary": "첫 번째 퀘스트 완료",
        "story_data": {
            "world_level": 1,
            "experience": 100,
            "completed_quest_count": 1,
            "metadata": {}
        },
        "created_at": datetime.utcnow().isoformat(),
        "updated_at": datetime.utcnow().isoformat(),
    }