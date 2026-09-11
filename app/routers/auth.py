import random

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.security import create_access_token
from app.database.dependencies import get_db
from app.models.user import User
from app.schemas.auth import (
    GuestLoginRequest,
    GuestLoginResponse,
    GuestUserResponse,
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)

ADVENTURER_NAMES = [
    "새싹 모험가",
    "숲길 탐험가",
    "별빛 관찰자",
    "구름 수집가",
    "초록빛 발견가",
]


@router.post(
    "/guest",
    response_model=GuestLoginResponse,
    status_code=status.HTTP_201_CREATED,
    operation_id="createGuestSession",
    summary="Create Guest Session",
    description="""
Creates a temporary Questart user and issues a Questart access token.

This endpoint does not require Google login, an email address, or a password.
The returned access token must be used for subsequent authenticated API calls.
""",
)
def create_guest_session(
    payload: GuestLoginRequest,
    db: Session = Depends(get_db),
) -> GuestLoginResponse:
    display_name = (
        payload.display_name.strip()
        if payload.display_name and payload.display_name.strip()
        else random.choice(ADVENTURER_NAMES)
    )

    user = User(
        display_name=display_name,
        is_guest=True,
        onboarding_completed=False,
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    access_token, expires_in = create_access_token(
        subject=str(user.id),
        additional_claims={
            "is_guest": True,
        },
    )

    return GuestLoginResponse(
        access_token=access_token,
        token_type="bearer",
        expires_in=expires_in,
        is_new_user=True,
        user=GuestUserResponse(
            id=str(user.id),
            display_name=user.display_name,
            is_guest=user.is_guest,
            onboarding_completed=user.onboarding_completed,
        ),
    )