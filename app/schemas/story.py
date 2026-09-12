from typing import Any

from pydantic import BaseModel
from pydantic import Field

from app.schemas.quest import QuestResponse


class StoryData(BaseModel):
    world_theme: str | None = Field(
        default=None,
        description="세계관 테마",
        examples=["숲 속 마을"],
    )

    population: int = Field(
        default=10,
        description="세계 인구 수",
        examples=[10],
    )

    happiness: int = Field(
        default=50,
        description="세계 행복도",
        examples=[50],
    )

    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="추가 게임 데이터",
    )


class CreateStoryRequest(BaseModel):
    user_id: str = Field(
        description="스토리를 생성할 사용자 ID",
    )

    title: str = Field(
        description="스토리 제목",
        examples=["햇살마을의 시작"],
    )

    world_name: str = Field(
        description="세계 이름",
        examples=["햇살마을"],
    )

    summary: str = Field(
        description="스토리 요약",
        examples=[
            "아이에게 새로운 모험이 시작되었다."
        ],
    )

    story_data: StoryData = Field(
        description="세계관 상태 데이터",
    )


class CreateStoryResponse(BaseModel):
    success: bool = Field(
        description="생성 성공 여부",
        examples=[True],
    )

    story_id: str = Field(
        description="생성된 스토리 ID",
    )

class StorySummaryResponse(BaseModel):
    story_id: str

    title: str

    world_name: str

    current_level: int

    total_experience: int

    completed_quest_count: int

    created_at: str


class StoryDetailResponse(BaseModel):
    story_id: str

    user_id: str

    title: str

    world_name: str

    summary: str

    current_level: int

    total_experience: int

    completed_quest_count: int

    story_data: StoryData

    quests: list[QuestResponse]

    created_at: str

    updated_at: str