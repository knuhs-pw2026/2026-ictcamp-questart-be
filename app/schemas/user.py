from pydantic import BaseModel
from pydantic import Field


class CreateUserRequest(BaseModel):
    display_name: str = Field(
        description="사용자 이름",
        examples=["홍길동"]
    )


class UserResponse(BaseModel):
    user_id: str
    display_name: str

    level: int
    experience: int

    created_at: str