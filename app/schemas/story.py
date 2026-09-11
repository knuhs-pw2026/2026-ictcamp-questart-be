from typing import Any

from pydantic import BaseModel
from pydantic import Field


class StoryData(BaseModel):
    world_level: int = Field(
        description="세계 레벨",
        examples=[1]
    )

    experience: int = Field(
        description="세계 경험치",
        examples=[100]
    )

    completed_quest_count: int = Field(
        description="완료 퀘스트 수",
        examples=[5]
    )

    metadata: dict[str, Any] = Field(
        default_factory=dict
    )


class CreateStoryRequest(BaseModel):
    user_id: str = Field(
        description="스토리 소유 사용자 ID"
    )

    title: str = Field(
        description="스토리 제목"
    )

    world_name: str = Field(
        description="세계 이름"
    )

    summary: str = Field(
        description="스토리 요약"
    )

    story_data: StoryData


class CreateStoryResponse(BaseModel):
    success: bool
    story_id: str


class StoryResponse(BaseModel):
    story_id: str
    user_id: str

    title: str
    world_name: str

    summary: str

    story_data: StoryData

    created_at: str
    updated_at: str