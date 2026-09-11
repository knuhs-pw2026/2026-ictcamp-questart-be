from pydantic import BaseModel
from pydantic import Field


class CreateQuestRequest(BaseModel):
    story_id: str = Field(
        description="스토리 ID"
    )

    title: str = Field(
        description="퀘스트 제목",
        examples=[
            "햇살마을 광장 청소하기"
        ],
    )

    description: str = Field(
        description="퀘스트 설명",
        examples=[
            "광장을 10분 동안 정리해보세요."
        ],
    )

    reward_xp: int = Field(
        description="완료 시 지급 경험치",
        examples=[100],
    )

class CreateQuestResponse(BaseModel):
    success: bool

    quest_id: str

    status: str


class QuestResponse(BaseModel):
    quest_id: str

    story_id: str

    title: str = Field(
        description="퀘스트 제목",
        examples=["공원 산책하기"],
    )

    description: str = Field(
        description="퀘스트 설명",
        examples=[
            "10분 동안 주변 나무를 관찰해 보세요."
        ],
    )

    reward_xp: int = Field(
        description="획득 경험치",
        examples=[100],
    )

    status: str = Field(
        description="퀘스트 상태",
        examples=["active"],
    )


class QuestListResponse(BaseModel):
    quests: list[QuestResponse]


class CompleteQuestRequest(BaseModel):
    story_id: str = Field(
        description="스토리 ID",
    )

    quest_id: str = Field(
        description="퀘스트 ID",
    )


class CompleteQuestResponse(BaseModel):
    success: bool

    experience_gained: int = Field(
        description="획득 경험치",
        examples=[100],
    )

    new_level: int = Field(
        description="적용 후 레벨",
        examples=[2],
    )

    completed_quest_count: int = Field(
        description="총 완료 퀘스트 수",
        examples=[3],
    )