import uuid

from fastapi import APIRouter

from app.schemas.user import (
    CreateUserRequest,
    UserResponse,
)

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post(
    "",
    operation_id="createUser",
    summary="사용자 생성",
    description="""
새로운 사용자를 생성합니다.

Use when:
- 회원가입
- 최초 로그인
- 신규 플레이어 등록
"""
)
def create_user(
    request: CreateUserRequest
):
    return UserResponse(
        user_id=str(uuid.uuid4()),
        display_name=request.display_name,
        level=1,
        experience=0,
        created_at="2026-09-11T00:00:00Z"
    )