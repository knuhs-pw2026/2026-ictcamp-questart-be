from pydantic import BaseModel
from pydantic import Field


class UserResponse(BaseModel):
    user_id: str = Field(
        description="사용자 고유 식별자",
        examples=["4eb4b95f-93c3-4d95-b58a-c3ad0d4b1f20"],
    )

    display_name: str = Field(
        description="사용자 표시 이름",
        examples=["홍길동"],
    )

    level: int = Field(
        description="현재 사용자 레벨",
        examples=[1],
    )

    experience: int = Field(
        description="현재 누적 경험치",
        examples=[0],
    )

    created_at: str = Field(
        description="사용자 생성 시각",
    )


class UserProgressResponse(BaseModel):
    user_id: str

    level: int = Field(
        description="현재 레벨",
        examples=[3],
    )

    experience: int = Field(
        description="누적 경험치",
        examples=[650],
    )

    story_count: int = Field(
        description="보유 스토리 개수",
        examples=[1],
    )

    completed_quest_count: int = Field(
        description="완료한 퀘스트 개수",
        examples=[12],
    )