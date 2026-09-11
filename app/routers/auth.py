from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from google.oauth2 import id_token
from google.auth.transport import requests

from app.core.config import settings
from app.core.security import create_access_token

from app.database.dependencies import get_db

from app.models.user import User

from app.schemas.auth import (
    GoogleLoginRequest,
    LoginResponse,
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)

@router.post(
    "/google",
    operation_id="googleLogin",
    summary="Google Login",
    description="""
Exchange a Google ID Token for a Questart JWT.

Use when:
- User signs into Questart
- User registers via Google

Returns a Questart access token.

If the user does not exist,
a new user account is automatically created.
"""
)
def google_login(
    request: GoogleLoginRequest,
    db: Session = Depends(get_db),
):
    try:
        token_info = id_token.verify_oauth2_token(
            request.id_token,
            requests.Request(),
            settings.GOOGLE_CLIENT_ID,
        )

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid Google token",
        )

    google_id = token_info["sub"]

    email = token_info["email"]

    display_name = token_info.get(
        "name",
        "Questart User"
    )

    profile_image = token_info.get(
        "picture"
    )

    user = (
        db.query(User)
        .filter(User.google_id == google_id)
        .first()
    )

    if not user:
        user = User(
            google_id=google_id,
            email=email,
            display_name=display_name,
            profile_image_url=profile_image,
        )

        db.add(user)
        db.commit()
        db.refresh(user)

    access_token = create_access_token(
        str(user.id)
    )

    return LoginResponse(
        access_token=access_token,
        user_id=str(user.id),
        display_name=user.display_name,
    )